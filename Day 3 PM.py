# import random

# weather_list = ["sunny", "windy", "hail", "raining"]

# weather = random.choice(weather_list)

# print(f"todays weather will be {weather}")

# if weather == "sunny":
#     print("it will be sunny, dont forget your suncream")
# elif weather == "windy":
#     print("high wind warning please be careful")
# elif weather == "hail":
#     print("it will be hailing so maybe take your umbrella")
# elif weather == "raining":
#     print("it will be raining heavily so best take your umbrella")



# def welcome():
#     user_name = input("enter your name")
#     print(f"hello, {user_name}")

#     welcome()
#     welcome()

import random

weather = random.choice(weather_list)

def weather_forecast():
    weather_list = ["sunny", "windy", "hail", "raining"]
    print(f"todays weather will be {weather}")
if weather == "sunny":
    print("it will be sunny, dont forget your suncream")
elif weather == "windy":
    print("high wind warning please be careful")
elif weather == "hail":
    print("it will be hailing so maybe take your umbrella")
elif weather == "raining":
    print("it will be raining heavily so best take your umbrella")
