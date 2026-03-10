from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from datetime import datetime
from app.data.database import Base


# -------------------------
# Users Table
# -------------------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    age = Column(Integer, nullable=False)
    height_cm = Column(Float, nullable=False)
    diet_preference = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


# -------------------------
# User Metrics Table
# -------------------------
class UserMetrics(Base):
    __tablename__ = "user_metrics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    bmi = Column(Float, nullable=False)
    bmr = Column(Float, nullable=False)
    tdee = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


# -------------------------
# Calorie Plans Table
# -------------------------
class CaloriePlan(Base):
    __tablename__ = "calorie_plans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    maintenance_calories = Column(Integer)
    target_calories = Column(Integer)
    deficit = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)


# -------------------------
# Weight Logs Table
# -------------------------
class WeightLog(Base):
    __tablename__ = "weight_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    weight_kg = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
