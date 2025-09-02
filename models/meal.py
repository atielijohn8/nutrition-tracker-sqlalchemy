from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base, session
from .meal_food import MealFood
from .food_item import FoodItem

class Meal(Base):
    __tablename__ = 'meals'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    daily_calorie_limit_id = Column(Integer, ForeignKey('daily_calorie_limits.id'))
    
    daily_calorie_limit = relationship("DailyCalorieLimit", back_populates="meals")
    
    def create(self):
        session.add(self)
        session.commit()
        return self
    
    def delete(self):
        session.delete(self)
        session.commit()
    
    @classmethod
    def get_all(cls):
        return session.query(cls).all()
    
    @classmethod
    def find_by_id(cls, id):
        return session.query(cls).filter(cls.id == id).first()
    
    def add_food(self, food_item, quantity=1.0):
        meal_food = MealFood(meal_id=self.id, food_item_id=food_item.id, quantity=quantity)
        session.add(meal_food)
        session.commit()
    
    def get_foods(self):
        return session.query(FoodItem, MealFood.quantity).join(MealFood).filter(MealFood.meal_id == self.id).all()
    
    def total_calories(self):
        foods = self.get_foods()
        return sum(food.calories * quantity for food, quantity in foods)
    
    def __repr__(self):
        return f"<Meal(name='{self.name}', date='{self.date}')>"