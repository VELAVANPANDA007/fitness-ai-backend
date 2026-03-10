# backend/app/domain/calorie_service.py

def generate_calorie_plan(tdee: float):
    maintenance = int(tdee)

    # 20% safe deficit
    deficit = int(maintenance * 0.20)
    target_calories = maintenance - deficit

    # Safety floor (never too low)
    if target_calories < 1200:
        target_calories = 1200
        deficit = maintenance - target_calories

    return {
        "maintenance_calories": maintenance,
        "target_calories": target_calories,
        "deficit": deficit
    }
