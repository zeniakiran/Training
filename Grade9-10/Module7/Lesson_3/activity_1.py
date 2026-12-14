# MY DAILY WEATHER CHECKER

# PART 1 - GETTING USER DETAILS

location = input("Which city do you live in? ")
temperature = float(input("Enter the current temperature in Celsius: "))


# PART 2 - SIMPLE IF CONDITION

if temperature > 35:
    print("Alert: Extreme heat outside!")


# PART 3 - IF-ELSE CONDITION

if temperature > 25:
    print("It's a nice time for outdoor activities!")
else:
    print("It might be chilly. Wear something warm!")


# PART 4 - IF-ELIF-ELSE CONDITIONS

if temperature > 35:
    print("Today's weather: Extremely Hot")
elif temperature > 25:
    print("Today's weather: Pleasant")
elif temperature > 15:
    print("Today's weather: Mild and Cool")
else:
    print("Today's weather: Very Cold")


# PART 5 - DATETIME AND CALENDAR MODULES

import datetime
import calendar

current_time = datetime.datetime.now()

print("Selected City:", location)
print("Current Date and Time:", current_time)

print(calendar.calendar(current_time.year))