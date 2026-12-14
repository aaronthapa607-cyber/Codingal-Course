print("=== Swimming Pool Entry Checker ===")

age = int(input("How old are you?: "))
can_swim = input("Can you swim 25 metres? (Yes / No): ").strip().capitalize()
adult_here = input("Is an adult with you? (Yes / No): ").strip().capitalize()

print()
print("=" * 64)
print("=== Entry Decision ===")
print("=" * 64)

if can_swim != "Yes" and can_swim != "No":
    print("Input error: Please answer the swimming question with yes or no.")
else:
    if age < 4:
        print("Age group: Toddler")
    elif age < 12:
        print("Age group: Child")
    elif age < 18:
        print("Age group: Teen")
    else:
        print("Age group: Adult")

    if can_swim == "Yes" and adult_here == "Yes":
        print("Deep pool: Allowed - you can swim and an adult is with you.")

    if age < 12 or can_swim == "No":
        print("Shallow end: Stay in the shallow end today.")

    if not (adult_here == "Yes"):
        print("Reminder: No adult with you - tell the lifeguard.")

print("=" * 64)