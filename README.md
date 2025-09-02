# Food & Nutrition Tracker

A CLI-based application for tracking food items, meals, and daily calorie intake. Built with Python, SQLAlchemy ORM, and SQLite, this project demonstrates database modeling, relationships, and interactive command-line

## Features

### Food Management
-  Add food items with nutritional information (calories, protein, carbs, fat)
-  Update existing food items
-  Delete food items
-  View all food items
-  Search foods by calorie range or minimum protein content

### Meal Tracking
-  Create meals (e.g., Breakfast, Lunch, Dinner)
-  Add multiple food items to meals with quantities
-  View meal details with total calories
-  Delete meals

### Daily Calorie Management
-  Set daily calorie limits
-  Track progress against calorie goals
-  View daily consumption summary
-  Monitor remaining calories

## Installation & Setup
- git clone git@github.com:atielijohn8/nutrition-tracker-sqlalchemy.git
- cd nutrition-tracker-sqlalchemy
1. **Install Dependencies**
   pipenv install
   pipenv shell

2. **Run the Application**
   python main.py

## Database Schema

### Models
- FoodItem -> Stores food details (name, category, calories, protein, carbs, fat)
- Meal -> Stores meal info (name, date)
- DailyCalorieLimit -> Tracks calorie goals per day
- MealFood -> Junction table linking meals and foods with quantities

### Relationships
- One-to-Many: DailyCalorieLimit -> Meals
- Many-to-Many: Meals <-> FoodItems (via MealFood junction table)

## Usage Examples

### Adding a Food Item
1. Select Manage Food Items -> Add Food Item
2. Enter food details:
   - Name: Chicken
   - Category: Protein
   - Calories: 165
   - Protein: 31g
   - Carbs: 0g
   - Fat: 3.6g

### Creating a Meal
1. Select Manage Meals -> Create Meal
2. Enter meal name: Breakfast
3. Enter date or press Enter for today

### Logging Food to Meal
1. Select Manage Meals -> Add Food to Meal
2. Enter meal ID and food ID
3. Specify quantity (servings)

### Setting Daily Calorie Limit
1. Select Manage Daily Calorie Limits -> Set Daily Calorie Limit
2. Enter date and calorie limit (e.g., 2000)

### Viewing Progress
1. Select View Daily Progress
2. Enter date or press Enter for today
3. See consumption vs. limit with status

## Data Structures Used

- Lists: Store search results and meal food collections
- Tuples: Represent fixed categories
- Dictionaries: Map CLI menu options to functions

## Validation & Error Handling

-  Calories must be > 0
-  Protein, carbs, fat must be ≥ 0
-  Input validation for all user entries
-  Informative error messages

## Project Structure

nutrition-tracker-sqlalchemy/
├── models/
│   ├── __init__.py
│   ├── database.py
│   ├── food_item.py
│   ├── meal.py
│   ├── daily_calorie_limit.py
│   └── meal_food.py
├── lib/
│   ├── __init__.py
│   └── cli.py
├── main.py
├── README.md
├── Pipfile
└── nutrition_tracker.db (created on first run)

## ORM Methods Implemented

Each model class includes:
- create(): Add new record to database
- delete(): Remove record from database
- get_all(): Retrieve all records
- find_by_id(): Find record by ID
- Additional search methods for specific use cases

## CLI Navigation

The application uses an intuitive menu system with:
- Main menu with 6 primary options
- Sub-menus for detailed operations
- Input validation and error handling
- Clear status messages and confirmations
- Loop-based navigation until user exits