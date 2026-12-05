from models import db, Mission

INITIAL_MISSIONS = [
    {
        "title": "Fechar a torneira ao escovar os dentes",
        "description": "Evita o desperdício contínuo durante a escovação.",
        "points_reward": 20,
        "co2_kg": 0.05,
        "water_liters": 12.0,
    },
    {
        "title": "Usar garrafa reutilizável o dia todo",
        "description": "Substitui copos ou garrafas plásticas descartáveis.",
        "points_reward": 30,
        "co2_kg": 0.25,
        "water_liters": 2.0,
    },
    {
        "title": "Apagar luzes ao sair dos ambientes",
        "description": "Reduz o consumo elétrico desnecessário em casa ou na escola.",
        "points_reward": 20,
        "co2_kg": 0.30,
        "water_liters": 0.0,
    },
    {
        "title": "Ir a pé, de bicicleta ou transporte público",
        "description": "Diminui emissões de carbono em trajetos curtos e médios.",
        "points_reward": 45,
        "co2_kg": 1.40,
        "water_liters": 0.0,
    },
]


def seed_missions() -> None:
    if Mission.query.count() == 0:
        for item in INITIAL_MISSIONS:
            db.session.add(Mission(**item))
        db.session.commit()
