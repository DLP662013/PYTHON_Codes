task = input("\n\nEnter your task : ")
time = int(input(f"Enter how much time you spent on {task} in minutes : "))

print("Your task is added to your to-do-list! \nTask: ", task, " \nTime: ", time, "minutes")

if time > 30 : print(f"Superb! You have completed doing {task} for more than 30 minutes")

elif time == 30 : print(f"Superb! You have completed doing {task} for 30 minutes")

else : print(f"Sorry! You have to do {task} for ", 30-time, "minutes more")


