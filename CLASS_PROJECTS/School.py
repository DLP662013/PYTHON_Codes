
# ======================================================
# |-------------------- SCHOOL -------------------------|
# ======================================================

# Opening-Part -> starting the project

print("Hello!, Agent")
print()
print(f"Glad to meet you, Agent!. Here you can calculate almost anything regarding a school")
print("\n")

# Calculating-Part -> store the details entered by the Agent for his in & out groceries, in the form of a variable 

print(f"Enter all the details asked about your school to calculate...")
print()
school_name = str(input("Enter the school name, Agent : "))
total_no_of_students = int(input("Enter how many student are studying in your school, Agent : "))
fees_per_head = float(input("Enter how much your school charges a student to study in your school (in lakhs (in rupees(₹))) (means the fees), Agent : "))
total_no_of_teachers = int(input("Enter how many teachers are teaching in your school : ")) - 9
teacher_salary = str(input("Enter true if your school gives salary based on their subjects, or else false (in rupees(₹)), Agent : ")).strip().lower()
other_costs = float(input("Enter the other costs of your school (in rupees(₹)) (for example -> Electricity, Maintainance), Agent"))
print()
total_money = total_no_of_students * fees_per_head
print(f"Total money earned from the school with out cutting off the balances : ₹{total_money} lakhs")

if teacher_salary == "true" : 
    HOD_Teacher_Salary = float(input("Enter how much your school gives salary to a HOD teacher (1 HOD teacher), Agent : "))
    Math_Teacher_Salary = float(input("Enter how much your school gives salary to a Math teacher (1 Math teacher), Agent : "))
    Science_Teacher_Salary = float(input("Enter how much your school gives salary to a Science teacher (1 Science teacher), Agent : "))
    Social_Teacher_Salary = float(input("Enter how much your school gives salary to a Social teacher (1 Social teacher), Agent : "))
    English_Teacher_Salary = float(input("Enter how much your school gives salary to a English teacher (1 English teacher), Agent : "))
    L_2_Teacher_Salary = float(input("Enter how much your school gives salary to a L-2 teacher (1 L-2 teacher), Agent : "))
    L_3_Teacher_Salary = float(input("Enter how much your school gives salary to a L-3 teacher (1 L-3 teacher), Agent : "))
    Games_Teacher_Salary = float(input("Enter how much your school gives salary to a Games teacher (1 Gamesteacher), Agent : "))
    Other_Teachers_Salary = float(input("Enter how much your school gives salary to the other teachers (for example -> Arts, AI, Activities) (1 teacher), Agent : "))
    print()
    total_teachers_salary = Math_Teacher_Salary + Science_Teacher_Salary + Social_Teacher_Salary + English_Teacher_Salary + L_2_Teacher_Salary + L_3_Teacher_Salary + Games_Teacher_Salary + Other_Teachers_Salary + HOD_Teacher_Salary * total_no_of_teachers
    print(f"Total teachers salary : ₹{total_teachers_salary}")
elif teacher_salary == "false" : 
    teaching_staff_salary_per_head =  float(input("Enter how much you give salary to a teacher in your school, Agent : "))
    total_teachers_salary = teaching_staff_salary_per_head * total_no_of_teachers
    print(f"Total Teachers salary : ₹{total_teachers_salary}")

else : 
    print("Cannot Calculate")

print()
profit = total_money - total_teachers_salary - other_costs
print(f"Your school's Profit : ₹{profit}")
print()

# Closing-Part -> Stopping the project with some texts

print(f"Your school name : {school_name}")
print(f"Number of students stdying in your school : {total_no_of_students}")
print(f"Number of teacher teaching in your school : {total_no_of_teachers}")
print(f"Total money you gain from your school with out salaries and other costs : ₹{total_money}")
print(f"Total money your school needs to give as Teachers salary : ₹{total_teachers_salary}")
print(f"Total money you get as profits : ₹{profit}")


