=========1==============
print("===========================")
def display_welcome():
    print("  Welcome to python")
    print("     Let's Learn function!")

display_welcome()
# display_welcome()
# display_welcome()
print("============================")


# =================2===================

def display_student_card(name,age,course):
    print("+--------------------------------------+")
    print(f"|         STUDENT PROFILE              |")  
    print("+--------------------------------------+")           
    print(f"|Name   :{name:^23}       |" )
    print(f"|Age    :{age:^23}       |")
    print(f"|course :{course:^23}       |")
display_student_card("Neha",18,"B.tech ")
display_student_card("Priya",19,"BCA ")
display_student_card("Aman",20,"B.Sc")

print("+--------------------------------------+")
print(len("+--------------------------------------+"))


def calculate_square(number):
    square=number**2
    print(f"square:",square)

def calculated_cube(number):
    cube=number**3
    print("cube:",cube)
def calculated_double(number):
    double=number*2
    print("double:",double)


calculate_square(4)
calculated_cube(4)
calculated_double(4)



# ===============4=================
def calculate_simple_interest(principal,rate,time):
     si=principal*rate*time/100
     amount=principal+si
     print("pricipal:",principal)
     print("Rate:",rate)
     print("time:",time)
     print("simple interest:",si)
     print("total amount:",amount)

calculate_simple_interest(5000,5,3)



# =====================5===========================

def check_even_odd(number):
    if number%2==0:
        print(f"{number} is even number")
    else:
        print(f"{number} is odd number")
    
check_even_odd(12)
check_even_odd(7)
    
# orrrr=======

def check_even_odd(number):
    if number % 2 == 0:
        print(number, "is an Even number.")
    else:
        print(number, "is an Odd number.")

check_even_odd(12)
check_even_odd(7)


# ==============6==============
def find_largest(num_1,num_2):
    if  num_1>num_2:
        return num_1
    else:
        return num_2
result=find_largest(40,30)
print("largest number:",result)
# find_largest(40,30)




# ======================7==================
def celsius_to_fahrenheit(celsius):
     fahrenheit = (9/5) * celsius + 32
     return fahrenheit
def fahrenheit_to_celsius(fahrenheit):
     celsius = (5/9) * (fahrenheit - 32)
     return celsius
print("32")
print("37")

celsius_to_fahrenheit(32)
fahrenheit_to_celsius(37)



def us_to_fahrenheit(celsius):
    fahrenheit = (9/5) * celsius + 32
    return fahrenheit


def fahrenheit_to_celsius(fahrenheit):
    celsius = (5/9) * (fahrenheit - 32)
    return celsius


result1 = us_to_fahrenheit(37)
result2 = fahrenheit_to_celsius(98.6)


# print("Fahrenheit:", result1)
# print("Celsius:", result2)




# ==================8====================
def calculate_sum_1(a, b):
    print(a + b)


def calculate_sum_2(a, b):
    return a + b



result_1= calculate_sum_1(10,20)
result_2= calculate_sum_2(10,20)

print("result from first fuction:",result_2)
print("result from second function:",result_1)





# # ================9================def message():

def calculated_result(mark_1,mark_2,mark_3,mark_4,mark_5):
    total=mark_1+mark_2+mark_3+mark_4+mark_5
    percentage= (total/500)*100
    return total,percentage
   
total,percentage = calculated_result(75,80,65,90,70)

print("total Mark",total)
print("percentage",percentage,"%")


# ===================10==================

def rectangle_details(length,breadth):
    Area = length*breadth
    Parimeter=2*(length+breadth)
    return Area , Parimeter
Area,Parimeter=rectangle_details(10,5)
print("Area:",Area)
print("perimeter:",Parimeter)
    
# ==============11==================


def greet_user(name, message="Welcome to Python!"):
    print("Hello", name + "!")
    print(message)
    print()


# A. Pass both arguments
greet_user("Rahul", "Good Morning!")

# B. Use the default message
greet_user("Priya")

# C. Pass the message using a keyword argument
greet_user("Aman", message="Keep Learning!")

# D. One more name of your choice
greet_user("Neha", "Keep practicing!")


# ================12==================
# Electricity Bill
def calculated_electric_bill(units,rate=7):
    bill=units*rate
    return bill
    bill_1 =calculated_electric_bill(100)
    bill_2 =calculated_electric_bill(100,8)
    bill_3 =calculated_electric_bill(rate=6,units=100)
    
    print("bill_1:",bill_1)
    print("bill_2:",bill_2)
    print("bill_3:",bill_3)



# =============15=================
def sum_of_digit(number):
    n1=number//100
    n2=(number//10)%10
    n3=number%10

    sum=n1+n2+n3
    return sum

    sum=sum_of_digits(482)
    print("Sum of digit:",sum)



orrrrrr

def sum_of_digit(number):
    total=0
    while number>0:
        digit = number%10
        total = total + digit
        number = number//10
    return

result = sum_of_digit(482)
print("Sum of digits:",result)


def display_student_report(name,subject1,subject2,subject3):
    
    total=subject1+subject2+subject3
    percentage=(total/400)*100
    print("===================================================")
    print("                   STUDENT REPORT                                ")
    print("Name:",{name})
    print("Subject 1:",{subject1})
    print("Subject 2:",{subject2})
    print("Subject:",{subject3})
    print("---------------------------------------------")
    print("Total:",{total})
    print("Total:",{percentage})
    print("Result:",{"pass"})
    print("=============================================")
display_student_report("Rahul", 75, 80, 65)
display_student_report("neha", 95, 40, 85)



def display_student_report(name, subject1, subject2, subject3):

    total = subject1 + subject2 + subject3
    percentage = (total / 300) * 100

    print("===================================================")
    print("                  STUDENT REPORT")
    print("===================================================")
    print("Name:", name)
    print("Subject 1:", subject1)
    print("Subject 2:", subject2)
    print("Subject 3:", subject3)
    print("----------------------------------------------------")
    print("Total:", total)
    print("Percentage:", percentage, "%")

    if percentage >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")

    print("===================================================")


display_student_report("Rahul", 75, 80, 65)
# display_student_report("Neha", 95, 40, 85)















