from sqlalchemy import Column, Integer, Date, Float
from sqlalchemy.orm import relationship, validates
from .database import Base, session

class DailyCalorieLimit(Base):
    __tablename__ = 'daily_calorie_limits'
    
    id = Column(Integer, primary_key=True)
    date = Column(Date, nullable=False, unique=True)
    calorie_limit = Column(Float, nullable=False)
    
    meals = relationship("Meal", back_populates="daily_calorie_limit")
    
    @validates('calorie_limit')
    def validate_calorie_limit(self, key, value):
        if value <= 0:
            raise ValueError("Calorie limit must be greater than 0")
        return value
    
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
    
    @classmethod
    def find_by_date(cls, date):
        return session.query(cls).filter(cls.date == date).first()
    
    def total_calories_consumed(self):
        return sum(meal.total_calories() for meal in self.meals)
    
    def remaining_calories(self):
        return self.calorie_limit - self.total_calories_consumed()
    
    def __repr__(self):
        return f"<DailyCalorieLimit(date='{self.date}', limit={self.calorie_limit})>"