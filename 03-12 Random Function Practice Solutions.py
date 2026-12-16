#==========================================
# CHALLENGE 1 - RANDOM WEATHER GENERATOR
# ==========================================
# Import the random module if you haven't already
# Create a list of 4 possible weather conditions
# Randomly select a weather condition
# Display the selected weather
# EXTENSION:
# Use if/elif/else to display different advice
# depending on the weather.

import random
weather_list = ["sunny", "windy", "hail", "raining"]

def randomize_weather():
    weather = random.choice(weather_list)
    print(f"Todays weather will be {weather}")

    if weather == "sunny":
        print("It will be sunny. Make sure to wear sunscreen")
    elif weather == "windy":
        print("High wind warning please take care")
    elif weather == "hail":
        print("It will be hailing bring an umbrella")
    elif weather == "raining":
        print("It will be raining heavily bring an umbrella")
randomize_weather()

  # ==========================================
# CHALLENGE 2 - PERSONALISED GREETING
# ==========================================
 
# Define a function called welcome()
# Ask the user for their name
# Print a personalised welcome message
# Call your function twice
 
def welcome():
    user_name = input("Enter your name: ")
    print(f"Hello, {user_name}")

welcome()
welcome()

 
# ==========================================
# CHALLENGE 3 - WEATHER FORECAST
# ==========================================
 
# Import the random module
# Define a function called weather_forecast()
# Create a list of weather conditions
# Randomly select the weather
# Use if/elif/else to display advice
# Call your function twice
 
import random

def weather_forecast():
    weather_list = ["sunny", "windy", "hail", "raining"]
    weather = random.choice(weather_list)
    print(f"Todays weather will be {weather}")
    if weather == "sunny":
        print("It will be sunny. Make sure to wear sunscreen")
    elif weather == "windy":
        print("High wind warning please take care")
    elif weather == "hail":
        print("It will be hailing bring an umbrella")
    elif weather == "raining":
        print("It will be raining heavily bring an umbrella")


weather_forecast()
weather_forecast()

# ==========================================
# CHALLENGE 4 - PERSONALISED CALCULATOR
# ==========================================
 
# Define a function called add_numbers()
# It should accept two parameters
# Add the numbers together
# Print the result
# Call the function three times
# using different numbers
 
def add_numbers(number1, number2):
    new_Number = number1 + number2
    print(new_Number)

add_numbers(2,7)
add_numbers(123,4)
add_numbers(7898, 1)


# ==========================================
# CHALLENGE 5 - DICE BATTLE
# ==========================================
 
# Define a function called dice_battle()
# Generate a random dice roll for the player
# Generate a random dice roll for the computer
# Display both results
# Use if/elif/else to decide the winner
# Call the function
 
# EXTENSION:
# Add a player_name parameter
import random

def dice_battle(player_name):

    player_roll = random.randint(1,6)
    cpu_roll = random.randint(1,6)

    print(f"{player_name} Rolled: {player_roll}")
    print(f"CPU Rolled: {cpu_roll}")

    if player_roll > cpu_roll:
        print(f"{player_name} Wins!!!!")
    elif player_roll < cpu_roll:
        print("CPU Wins!!!")
    else:
        print("Its a Draw")


player = input("Enter your name: ")


# dice_battle("Jim")
dice_battle(player)



