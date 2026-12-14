homework_minutes = int(input("How much time in minutes do you spend on homework?: "))

if homework_minutes > 60:
    plan = "Start homework now!"
    print("That is a long homework session.")
else:
    plan = "Finish homework quickly!"
    print("That is a short homework session.")

free_time = input("Is there free time after homework? (Yes / No): ")

if free_time == "yes":
    print("Reminder: Pick a hobby!")

print("=== DAILY PLAN ===")
print("Homework minutes:", homework_minutes)
print("Plan:", plan)
print("Free time:", free_time)