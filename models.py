from datetime import date
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    points = db.Column(db.Integer, default=0, nullable=False)
    co2_saved_kg = db.Column(db.Float, default=0.0, nullable=False)
    water_saved_liters = db.Column(db.Float, default=0.0, nullable=False)

    completions = db.relationship("MissionCompletion", backref="user", lazy=True)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    @property
    def level(self) -> int:
        # A cada 100 pontos, o jogador sobe 1 nível (mínimo nível 1)
        return (self.points // 100) + 1


class Mission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    points_reward = db.Column(db.Integer, nullable=False)
    co2_kg = db.Column(db.Float, default=0.0, nullable=False)
    water_liters = db.Column(db.Float, default=0.0, nullable=False)


class MissionCompletion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    mission_id = db.Column(db.Integer, db.ForeignKey("mission.id"), nullable=False)
    completed_on = db.Column(db.Date, default=date.today, nullable=False)

    __table_args__ = (
        db.UniqueConstraint("user_id", "mission_id", "completed_on", name="uq_daily_mission"),
    )
