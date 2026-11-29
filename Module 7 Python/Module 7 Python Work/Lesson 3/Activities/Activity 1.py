name = input("Enter your real name, agent: ")
gadget = input("Enter your favourite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
height_m = 1.65
is_active = True

print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Agent number:", agent_number, "-> type:", type(agent_number))
print("Speed rating", speed_rating, "-> type:", type(speed_rating))
print("Mission count:", mission_count, "-> type:", type(mission_count))
print("Height (m): ", height_m, "-> type:", type(height_m))
print("Is active:", is_active, "-> type:", type(is_active))

agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
mission_count_text = str(mission_count)
status_text = str(is_active)

print("Agent number as text:", agent_number_text, "-> type:", type(agent_number_text))
print("Speed rating as text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("Mission count as text:", mission_count_text, "-> type:", type(mission_count_text))
print("Is active as text:", status_text, "-> type:", type(status_text))

first_three = name[0:3]
last_letter = name[-1:]
code_name = first_three + last_letter
print(first_three)
print(last_letter)
print(code_name)

reversed_gadget = gadget[::-1]
print("Reversed gadget name:", reversed_gadget)