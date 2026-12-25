# Part-1: Ask for today's temperature
temperature = int(input("Enter today's temperature in Celcius(°c) : "))

# Part-2: Decide between the jacket and the T-shirt
if temperature < 20 :
    outfit = "jacket"
    print("It is cold today!")
    print(f"Wear a {outfit}")         
else : 
    outfit = "T-shirt"
    print("It is hot today!")
    print(f"Wear a {outfit}")

# Part-3: Ask wheather it's raining
is_raining = str(input("Is it raining right now(yes/no) : "))

# Part-4: Add an umbrella remainder only if it is raining
if is_raining == "yes" :
    print("Take an umbrella when you are going out!")

# Part-5: Ask for the wind speed
wind_speed = int(input("Enter your wind speed in kmph : "))

# Part-6: Decide wheather any storm breaker is needed or not
if wind_speed > 30 :
    needs_windbreaker = "yes"
    print("It is windy today!")
    print(f"Wear any wind breaker over your {outfit}")
else :
    needs_windbreaker = "no"
    print("It's not windy today!")
    print(f"You dont have wear any windbreaker over your {outfit}")

# Part-7: Ask wheather there are any puddles on the ground
puddles = str(input("Are there are any puddles on the ground (yes/no) : "))

# Part-8: Decide wheather boots or sneakers
if puddles == "yes" : 
    footwear = "boots"
    print("The ground is wet")
    print(f"Wear {footwear}")
else :
    footwear = "shoes"
    print("The ground is dry")
    print(f"Wear {footwear}")

# Part-9: Weather check completed
print("")
print("Weather outfit checker completed!")

# Part-10: Stopping the project
print("============== WEATHER OUTFIT CHECKER ==============")
print(f"Temperature : {temperature}")
print(f"outfit : {outfit}")
print(f"Raining : {is_raining}")
print(f"Wind-Breaker needed : {needs_windbreaker}")
print(f"Foot-Wear : {footwear}")
print("============= Your outfit selection is done ===============")