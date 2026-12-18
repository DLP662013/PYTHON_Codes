# A Football Match

#Part-1: Ask  the agent for the details
name = input("Enter your real name, Agent : ")
print()
gadget = input(f"Enter your favourite gadget, {name} : ")
print()

#Part-2: Store the details given by the Agent using different Data types
agent_number = 6
speed_rating = 6.7
mission_count = 7
height_m = 1.67
is_active = True

#Part-3: Print each detail along with it's data type
print(f"Name : {name}, -> type : {type(name)}")
print()
print(f"Gadget : {gadget}, -> type : {type(gadget)}")
print()
print(f"Agent's number : {agent_number}, -> type : {type(agent_number)}")
print()
print(f"Speed-rating : {speed_rating}, -> type : {type(speed_rating)}")
print()
print(f"Mission-count : {mission_count}, -> type : {type(mission_count)}")
print()
print(f"Height : {height_m}, -> type : {type(height_m)}")
print()
print(f"Is-Active : {is_active}, -> type : {type(is_active)}")
print()

#Part-4: Typecast and True/False value into the text
agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
mission_count_text = str(mission_count)
status_text = str(is_active)

print(f"Agent's number as text : {agent_number_text}, -> type : {type(agent_number_text)}")
print()
print(f"Speed-rating as text : {speed_rating_text}, -> type : {type(speed_rating_text)}")
print()
print(f"Mission-count as text : {mission_count_text}, -> type : {type(mission_count_text)}")
print()
print(f"Status as text : {status_text}, -> type : {type(status_text)}")
print()

#Part-5: Slice the name to create a secret code
first_three = name[0:3]
last_letter = name[-1:]
code_name = first_three + last_letter

print(f"Your first threee letters are {first_three}")
print()
print(f"Your last letter is {last_letter}")
print()
print(f"Your secret code is {code_name}")
print()