 
# -------------------------------------------------------
# |--------------SCHOOL CLUB MEMBER BADGE---------------|
# -------------------------------------------------------

# Opening-Part -> Starting the project
status = True
print(f"Stating the project : {status}, type : {type(status)}")
print("\n")

# Part-1 -> Store the details entered by the Agent to a variable
print("Hello, Agent! Enter all the details asked in the following")
print()
school_name = str(input("Enter your school name, Agent : "))
no_of_students = int(input("Enter the total number of students stydying in your school, Agent : "))
no_of_teachers = int(input("Enter the total number of teachers teaching in your school, Agent : "))
fees = float(input("Enter the total fees to study in your school(in lakhs), Agent (for example -> 6.7 lakhs): "))
holidays_session = bool(input("Is this is Holiday's session (True/False), Agent :"))
school_is_runnning = bool(input("Is your school is running (True/False) (means not the holiday session), Agent : "))
print()

# Part-2 -> Print the details given by the Agent which is stored in a variable
print("Your school details are her below, Agent :- ")
print()
print(f"School Name : {school_name}, -> type : {type(school_name)}")
print(f"Total number of Students : {no_of_students} students, -> type : {type(no_of_students)}")
print(f"Total number of Teachers : {no_of_teachers} teachers, -> type : {type(no_of_teachers)}")
print(f"Total school fees : {fees}lakh, -> type : {type(fees)}")
print(f"Holiday Session : {holidays_session}, -> type : {type(holidays_session)}")
print(f"School is running means not in Holiday session : {school_is_runnning}, -> type : {type(school_is_runnning)}")
print()

# Part-3 Changing the data-type of number of students in a class
students_in_class = int(input("Enter the number of students studying in a class, Agent : "))
print(f"Number of students studying in a class : {students_in_class}, -> type : {type(students_in_class)}")
print()

print("Now After changing the data type of number of students studying in a class (from integer to string) :- ")
students_in_class = str(students_in_class)
print(f"Data-Type of number of students stydying in a class : {type(students_in_class)}")
print()

print("Now After changing the data type of number of students studying in a class (from string to float) :- ")
students_in_class = float(students_in_class)
print(f"Data-Type of number of students stydying in a class : {type(students_in_class)}")
print()

# Closing-Part -> Stopping the project
status = True
print(f"Stopping the poject : {status}, -> type : {type(status)}")
print("\n")
print("Thank-You, Agent!")



