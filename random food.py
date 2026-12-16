# Import Python's random module
import random
 
# Create a list of possible meals
meals = ["carribean", "thai", "Burgers", "Hot Dog"]
 
print(f"Your Meal Options :\n {meals}" )
 
# Randomly select one item from the list
randomMeal = random.choice(meals)
 
# Display the result
print(f"Your Random Meal Tonight is {randomMeal}")