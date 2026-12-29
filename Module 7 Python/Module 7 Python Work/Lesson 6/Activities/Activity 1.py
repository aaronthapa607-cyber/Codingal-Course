print("=== Smart School Day Planner ===")

print("Answer 3 questions and I will plan your day! \n")

day = input("What day is it? (Monday to Sunday): ").strip().capitalize()
weather = input("What is the weather? (Sunny / Rainy / Cloudy): ").strip().capitalize()
homework = input("Is your homework done? (Yes / No): ").strip().capitalize()

print()
print("=" * 68)
print(f"=== Your Plan for {day} ===")
print("=" * 68)

if day in ("Saturday", "Sunday"):
    print("Day type: Weekend - enjoy your free time!")
elif day == "Monday":
    print("Day type: First day of the week. Pack your weekly planner.")
elif day == "Friday": 
    print("Day type: Last school day. Return library books today.")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type: Regular school day. Stay focused!")
else:
    print("Day type: Day not recognised. Please check your spelling.")
print()

if weather == "Sunny" and homework == "Yes": 
    print("After school: Head to the park - great weather and homework is done!")

if weather == "Rainy" or weather == "Cloudy": 
    print("Weather tip: Pack your umbrella - it may get wet outside.")

if not (homework == "Yes"): 
    print("Homework: Not done yet. Finish it before going out!")

if weather == "Rainy" and not (homework == "Yes"): 
    print("Best plan: Stay in, finish homework. then watch your favourite show.")
elif weather == "Sunny" and homework == "Yes" and not (day in ("Saturday", "Sunday")): 
    print("Best plan: All set for a great school day - you are prepared!")
elif day in ("Saturday", "Sunday") and weather == "Sunny":
    print("Best plan: Perfect weekend weather - head outside and have fun!")
else:
    print("Best plan: Take it one step at a time.")

print("=" * 68)
print()
print("Plan complete! Have a wonderful day!")