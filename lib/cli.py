from datetime import date
from models import FoodItem, Meal, DailyCalorieLimit, session

class MainMenu:
    CATEGORIES = ("Fruits", "Vegetables", "Grains", "Protein", "Dairy", "Fats", "Beverages", "Snacks")
    
    def __init__(self):
        self.running = True
    
    def run(self):
        print("Food & Nutrition Tracker")
        while self.running:
            print("\n1. manage_food_items \n2. manage_meals \n3. manage_calorie_limits \n4. Search_foods \n5. view_daily_progress \n6. Exit")
            choice = input("Choice: ").strip()
            
            actions = {"1": self.food_menu, "2": self.meal_menu, "3": self.calorie_menu, 
                      "4": self.search_menu, "5": self.view_progress, "6": self.exit}
            actions.get(choice, lambda: print("Invalid choice"))()
    
    def food_menu(self):
        while True:
            print("\n Food Items Menu:\n1. Add Food Item \n2. View All Food Items \n3. Update Food Item \n4. Delete Food Item \n5. Back to Main Menu")
            choice = input("Choice: ").strip()
            if choice == "1": self.add_food()
            elif choice == "2": self.view_foods()
            elif choice == "3": self.update_food()
            elif choice == "4": self.delete_food()
            elif choice == "5": break
            else: print("Invalid")
    
    def add_food(self):
        try:
            name = input("Name: ").strip()
            print("Categories:", ", ".join(self.CATEGORIES))
            category = input("Category: ").strip()
            if category not in self.CATEGORIES:
                return print("Invalid category")
            
            calories = float(input("Calories: "))
            protein = float(input("Protein (g): "))
            carbs = float(input("Carbs (g): "))
            fat = float(input("Fat (g): "))
            
            FoodItem(name=name, category=category, calories=calories, 
                    protein=protein, carbs=carbs, fat=fat).create()
            print(f"Added {name}")
        except Exception as e:
            print(f"Error: {e}")
    
    def view_foods(self):
        foods = FoodItem.get_all()
        if not foods: return print("No foods")
        for food in foods:
            print(f"ID:{food.id} {food.name} ({food.category}) - {food.calories}cal")
    
    def update_food(self):
        try:
            food = FoodItem.find_by_id(int(input("Food ID: ")))
            if not food: return print("Not found")
            
            food.name = input(f"Name ({food.name}): ") or food.name
            food.calories = float(input(f"Calories ({food.calories}): ") or food.calories)
            food.protein = float(input(f"Protein ({food.protein}): ") or food.protein)
            food.carbs = float(input(f"Carbs ({food.carbs}): ") or food.carbs)
            food.fat = float(input(f"Fat ({food.fat}): ") or food.fat)
            
            session.commit()
            print("Updated")
        except Exception as e:
            print(f"Error: {e}")
    
    def delete_food(self):
        try:
            food = FoodItem.find_by_id(int(input("Food ID: ")))
            if not food: return print("Not found")
            if input(f"Delete {food.name}? (y/N): ").lower() == 'y':
                food.delete()
                print("Deleted")
        except Exception as e:
            print(f"Error: {e}")
    
    def meal_menu(self):
        while True:
            print("\n Meals Menu:\n1. Create Meal \n2. View All Meals \n3. Add Food to Meal \n4. View Meal Details \n5. Delete Meal \n6. Back to Main Menu")
            choice = input("Choice: ").strip()
            if choice == "1": self.create_meal()
            elif choice == "2": self.view_meals()
            elif choice == "3": self.add_food_to_meal()
            elif choice == "4": self.meal_details()
            elif choice == "5": self.delete_meal()
            elif choice == "6": break
            else: print("Invalid")
    
    def create_meal(self):
        try:
            name = input("Meal name: ").strip()
            date_str = input("Date (YYYY-MM-DD) or Enter for today: ").strip()
            meal_date = date.fromisoformat(date_str) if date_str else date.today()
            
            Meal(name=name, date=meal_date).create()
            print(f"Created {name}")
        except Exception as e:
            print(f"Error: {e}")
    
    def view_meals(self):
        meals = Meal.get_all()
        if not meals: return print("No meals")
        for meal in meals:
            print(f"ID:{meal.id} {meal.name} - {meal.date} ({meal.total_calories():.1f}cal)")
    
    def add_food_to_meal(self):
        try:
            meal = Meal.find_by_id(int(input("Meal ID: ")))
            food = FoodItem.find_by_id(int(input("Food ID: ")))
            if not meal or not food: return print("Not found")
            
            quantity = float(input("Quantity: ") or "1")
            meal.add_food(food, quantity)
            print(f"Added {food.name} to {meal.name}")
        except Exception as e:
            print(f"Error: {e}")
    
    def meal_details(self):
        try:
            meal = Meal.find_by_id(int(input("Meal ID: ")))
            if not meal: return print("Not found")
            
            foods = meal.get_foods()
            print(f"\n{meal.name} - {meal.date}")
            if not foods: return print("No foods")
            
            for food, qty in foods:
                print(f"{food.name} x{qty} - {food.calories * qty:.1f}cal")
            print(f"Total: {meal.total_calories():.1f}cal")
        except Exception as e:
            print(f"Error: {e}")
    
    def delete_meal(self):
        try:
            meal = Meal.find_by_id(int(input("Meal ID: ")))
            if not meal: return print("Not found")
            if input(f"Delete {meal.name}? (y/N): ").lower() == 'y':
                meal.delete()
                print("Deleted")
        except Exception as e:
            print(f"Error: {e}")
    
    def calorie_menu(self):
        while True:
            print("\n Daily Calorie Limits Menu: \n1. Set Daily Calorie Limit \n2. View All Calorie Limits \n3. Delete Calorie Limit \n4. Back to Main Menu")
            choice = input("Choice: ").strip()
            if choice == "1": self.set_limit()
            elif choice == "2": self.view_limits()
            elif choice == "3": self.delete_limit()
            elif choice == "4": break
            else: print("Invalid")
    
    def set_limit(self):
        try:
            date_str = input("Date (YYYY-MM-DD) or Enter for today: ").strip()
            limit_date = date.fromisoformat(date_str) if date_str else date.today()
            
            existing = DailyCalorieLimit.find_by_date(limit_date)
            if existing:
                if input(f"Update existing {existing.calorie_limit}cal? (y/N): ").lower() == 'y':
                    existing.calorie_limit = float(input("New limit: "))
                    session.commit()
                    print("Updated")
                return
            
            limit = float(input("Calorie limit: "))
            DailyCalorieLimit(date=limit_date, calorie_limit=limit).create()
            print(f"Set limit: {limit}")
        except Exception as e:
            print(f"Error: {e}")
    
    def view_limits(self):
        limits = DailyCalorieLimit.get_all()
        if not limits: return print("No limits")
        for limit in limits:
            consumed = limit.total_calories_consumed()
            remaining = limit.remaining_calories()
            status = "" if remaining >= 0 else ""
            print(f"{limit.date} | {limit.calorie_limit}cal | Used:{consumed:.1f} | Left:{remaining:.1f} {status}")
    
    def delete_limit(self):
        try:
            limit = DailyCalorieLimit.find_by_id(int(input("Limit ID: ")))
            if not limit: return print(" Not found")
            if input(f"Delete limit for {limit.date}? (y/N): ").lower() == 'y':
                limit.delete()
                print(" Deleted")
        except Exception as e:
            print(f" Error: {e}")
    
    def search_menu(self):
        print("\n 1. Search By Calories \n 2. Search By Protein")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                min_cal, max_cal = float(input("Min cal: ")), float(input("Max cal: "))
                results = FoodItem.search_by_calories(min_cal, max_cal)
                print(f"\n{len(results)} foods found:")
                for food in results: print(f"{food.name} - {food.calories}cal")
            elif choice == "2":
                min_protein = float(input("Min protein: "))
                results = FoodItem.search_by_protein(min_protein)
                print(f"\n{len(results)} foods found:")
                for food in results: print(f"{food.name} - {food.protein}g protein")
        except Exception as e:
            print(f" Error: {e}")
    
    def view_progress(self):
        try:
            date_str = input("Date (YYYY-MM-DD) or Enter for today: ").strip()
            progress_date = date.fromisoformat(date_str) if date_str else date.today()
            
            limit = DailyCalorieLimit.find_by_date(progress_date)
            if not limit: return print(f" No limit set for {progress_date}")
            
            consumed = limit.total_calories_consumed()
            remaining = limit.remaining_calories()
            
            print(f"\n {progress_date}")
            print(f"Limit: {limit.calorie_limit} | Used: {consumed:.1f} | Left: {remaining:.1f}")
            print(" Within limit!" if remaining >= 0 else f" Over by {abs(remaining):.1f}!")
            
            if limit.meals:
                for meal in limit.meals:
                    print(f"- {meal.name}: {meal.total_calories():.1f}cal")
        except Exception as e:
            print(f" Error: {e}")
    
    def exit(self):
        print("Goodbye!")
        self.running = False