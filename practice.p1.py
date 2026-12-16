# print("you are exploring a castle and see 3 doors")
# DoorPicked = input("Which door do you choose? (red, blue, or green) ")
# if DoorPicked == "red":
#     print("You find a treasure chest filled with gold!")
#   newChoice = input("what do you want to do next: ")
# elif DoorPicked == "blue":
#     print("You encounter a sleeping dragon! You quietly back away.")
# elif DoorPicked == "green":
#     print("you enter a secret garden")
# else:
#     print("That's not a valid door. Please choose red, blue, or green.")
#

# print("you visit a potion shop")
# print("the shopkeeper reccommends a potion depending on how much gold you have")
# gold = int(input("how much gold do you have? "))
# if gold >= 100:
#     print("they can buy a powerful healing potion")
#   gold = gold - 100
# elif gold >= 50:
#   gold = gold - 30
#     print("they can buy a small healing potion")
# elif gold >= 20:
#   gold = gold - 20
#     print("they can buy a basic energy potion")
# elif gold < 20:
#     print("they dont have enough for a potion")

print("a castle guard blocks your path")
password = input("please enter password")
if password == "dragon":
    print("the guard opens the gate")
elif password == "castle":
    print("you are close but incorrect")
elif password == "help":
    print("try dragon")
else:
    print("the guard refuses to let them through")