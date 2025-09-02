from sqlalchemy import Column, Integer, Float, ForeignKey
from .database import Base

class MealFood(Base):
    __tablename__ = 'meal_foods'
    
    id = Column(Integer, primary_key=True)
    meal_id = Column(Integer, ForeignKey('meals.id'), nullable=False)
    food_item_id = Column(Integer, ForeignKey('food_items.id'), nullable=False)
    quantity = Column(Float, nullable=False, default=1.0)