from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import validates
from .database import Base, session

class FoodItem(Base):
    __tablename__ = 'food_items'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    calories = Column(Float, nullable=False)
    protein = Column(Float, nullable=False)
    carbs = Column(Float, nullable=False)
    fat = Column(Float, nullable=False)
    
    @validates('calories')
    def validate_calories(self, key, value):
        if value <= 0:
            raise ValueError("Calories must be greater than 0")
        return value
    
    @validates('protein', 'carbs', 'fat')
    def validate_nutrients(self, key, value):
        if value < 0:
            raise ValueError(f"{key} must be greater than or equal to 0")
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
    def search_by_calories(cls, min_cal, max_cal):
        return session.query(cls).filter(cls.calories.between(min_cal, max_cal)).all()
    
    @classmethod
    def search_by_protein(cls, min_protein):
        return session.query(cls).filter(cls.protein >= min_protein).all()
    
    def __repr__(self):
        return f"<FoodItem(name='{self.name}', calories={self.calories})>"