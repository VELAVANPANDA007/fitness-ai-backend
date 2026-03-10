# backend/app/domain/metrics_service.py

def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def calculate_bmr(weight_kg: float, height_cm: float, age: int) -> float:
    # Mifflin-St Jeor formula (male generic version)
    bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
    return round(bmr, 2)


def calculate_tdee(bmr: float, activity_level: str) -> float:
    multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725
    }

    multiplier = multipliers.get(activity_level, 1.2)
    return round(bmr * multiplier, 2)
