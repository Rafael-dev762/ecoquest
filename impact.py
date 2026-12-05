def calculate_collective_stats(users, goal_points: int = 5000) -> dict:
    total_points = sum(u.points for u in users)
    total_co2 = round(sum(u.co2_saved_kg for u in users), 2)
    total_water = round(sum(u.water_saved_liters for u in users), 1)
    progress_percent = min(100, int((total_points / goal_points) * 100)) if goal_points > 0 else 0

    return {
        "total_points": total_points,
        "total_co2": total_co2,
        "total_water": total_water,
        "goal_points": goal_points,
        "progress_percent": progress_percent,
    }
