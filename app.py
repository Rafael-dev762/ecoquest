from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
from datetime import date
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from sqlalchemy.exc import IntegrityError
from models import db, User, Mission, MissionCompletion
from seed import seed_missions
from impact import calculate_collective_stats

app = Flask(__name__)
app.config["SECRET_KEY"] = "troque-por-uma-chave-segura-em-producao"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ecoquest.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Faça login para concluir missões e salvar seu progresso.")
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)
    return wrapper


def get_current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return db.session.get(User, user_id)


@app.route("/")
def index():
    current_user = get_current_user()
    missions = Mission.query.order_by(Mission.id.asc()).all()
    all_users = User.query.order_by(User.points.desc()).all()
    collective = calculate_collective_stats(all_users, goal_points=2000)

    completed_today_ids = set()
    if current_user:
        today_completions = MissionCompletion.query.filter_by(
            user_id=current_user.id,
            completed_on=date.today()
        ).all()
        completed_today_ids = {c.mission_id for c in today_completions}

    return render_template(
        "index.html",
        current_user=current_user,
        missions=missions,
        completed_today_ids=completed_today_ids,
        ranking=all_users[:5],
        collective=collective,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if len(username) < 3 or len(password) < 4:
            flash("Usuário deve ter ao menos 3 caracteres e senha ao menos 4.")
            return redirect(url_for("register"))

        if User.query.filter_by(username=username).first():
            flash("Esse nome de usuário já existe.")
            return redirect(url_for("register"))

        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        session["user_id"] = user.id
        flash("Conta criada com sucesso! Bem-vindo ao EcoQuest.")
        return redirect(url_for("index"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session["user_id"] = user.id
            flash(f"Login realizado! Nível atual: {user.level}.")
            return redirect(url_for("index"))

        flash("Usuário ou senha inválidos.")
        return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("user_id", None)
    flash("Você saiu da sua conta.")
    return redirect(url_for("index"))


@app.route("/complete/<int:mission_id>", methods=["POST"])
@login_required
def complete_mission(mission_id):
    current_user = get_current_user()
    mission = db.get_or_404(Mission, mission_id)
    today = date.today()

    already_done = MissionCompletion.query.filter_by(
        user_id=current_user.id,
        mission_id=mission.id,
        completed_on=today
    ).first()

    if already_done:
        flash("Você já concluiu essa missão hoje!")
        return redirect(url_for("index"))

    try:
        completion = MissionCompletion(
            user_id=current_user.id,
            mission_id=mission.id,
            completed_on=today
        )
        current_user.points += mission.points_reward
        current_user.co2_saved_kg = round(current_user.co2_saved_kg + mission.co2_kg, 3)
        current_user.water_saved_liters = round(current_user.water_saved_liters + mission.water_liters, 2)

        db.session.add(completion)
        db.session.commit()
        flash(f"Missão concluída! +{mission.points_reward} pts.")
    except IntegrityError:
        db.session.rollback()
        flash("Essa missão já foi registrada hoje.")

    return redirect(url_for("index"))


with app.app_context():
    db.create_all()
    seed_missions()


if __name__ == "__main__":
    app.run(debug=True)
