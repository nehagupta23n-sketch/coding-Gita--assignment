# # =========1
# student_details = ["Aarav", 18, "B.Tech", 1]
# print(student_details)
# print(type(student_details))
# print(len(student_details))


# # ===================2
# language=  ["Python", "Java", "C", "C++", "JavaScript", "PHP"]
# print(language[0])
# print(language[2])
# print(language[-1])
# print(language[-2])
# print(f"Element at index -4:", language[-4])

# # ========================3

# cities = ["Delhi", "Mumbai", "Pune", "Jaipur", "Surat", "Kolkata"]
# cities[1] = "Ahmedabad"
# cities[-1] = "Chennai"
# print(cities)


# # =========================4
# numbers = [10, 20,30 , 40, 50 , 60 , 70, 80]
# print(f"first four:",numbers[:4])
# print(f"Index 2 to 5:",numbers[2:6])
# print(f"Alternative elements:",numbers[::2])
# print(f"Reverse:", numbers[::-1])



# # ============================5
# numbers = [8, 12, 16, 20, 24]

# for i in range(len(numbers)):
#     print(f"index {i}: {numbers[i]}")


# =========================6
# numbers = [8, 12, 16, 20, 24]
# i=0
# while i<len(numbers):
#     print("index" , i, ":" , numbers[i])
#     i += 1




#     # ===================7
# marks = [78, 85, 92, 66, 89]
# total=0
# i=0
# while i< len(marks):
#     total = total + marks[i]
#     i += 1
# avx
# result = ""
# i = len(digits) - 1

# while i >= 0:
#     result = result + str(digits[i])
#     i -= 1

# print(f"Reverse number: {result}")



# ========================9

# digits = [1,2,3,4,5,6,7,8]
# result = ""
# i = len(digits)-1

# while i >=0:
#     result = result + str(digits[i])
#     i -= 2
# print(f"Even numbers in reverse order: {result}")




==============================10
numbers = [10, -4, 0, 8, -2, 0, 5]

positive = 0
negative = 0
zero = 0

i = 0
while i < len(numbers):
    if numbers[i]>0:
        positive += 1
    elif numbers[i]<0:
        negative += 1
    else:
        zero += 1

    i +=1

print("Positive numbers:",positive)
print("Negative numbers:", negative)
print("Zeros:" , zero)




===============================11

numbers = [-1, -2, -3, -4, -5]

positive =0
negative =0
zero = 0
i = 0

while i < len(numbers):
    if numbers[i]>0:
        positive += 1
    elif numbers[i]<0:
        negative += 1
    else:
        zero += 1


    i += 1

print("positive number:", positive)    
print("Negative numbers:", negative)
print("zeros:" , zero)




=======================12

separate Even and odd values into two Lists

numbers = [3,8,1,6,9,4]

even_list = []
odd_list = []

for i in numbers:
    if i%2 ==0:
      even_list = even_list + [i]

    else:
        odd_list = odd_list + [i]

print("Even list:",even_list)
print("Odd_list:", odd_list)

===================13

# find the largest and smallest Elements
numbers = [14 , 5 , 29 , -3 , 18, 10]
largest_numbers = numbers[0]
smallest_numbers= numbers[0]

for i in numbers:
    if i > largest_numbers:
        largest_numbers = i
    if i <  smallest_numbers:
        smallest_numbers= i

print("Largest numbers:", largest_numbers)
print("smallest numbers:", smallest_numbers)




# ==========================13

first = [1, 2, 3, 2, 1]
second = [1, 2, 2, 3]

if first == first[::-1]:
    print("First list is a palindrom:", ("True"))
else:
    print("First list is a palindrom:", (False))


if second == second[::-1]:
    print("Second list is a palindrome:",("True"))
else:
     print("Second list is a palindrome:",("False"))



# ======================14


first = [ 10, 20, 30,40]
second = [10 , 20,30,40]
third = [10,20,40,30]


if first == second:
    print("first==second:",("True"))
else:
    print("first==second:",("False"))

if first == third:
     print("first==third:",("True"))
else:
     print("first==third:",("False"))

if second == third:
     print("second==third:",("True"))
else:
     print("second==third:",("False"))



# =============================15

first = []
second = []
third = first

if first == second:
    print("first==second:" ,("True"))
else:
    print("first==second:" ,("False"))

if first is second:
    print("first is second:",("True"))
else:
     print("first is second:",("False"))

if first == third:
    print(" first == third:",("True"))
else:
    print(" first == third:",("False"))

if first is third:
    print("first is third:",("True"))
else:
    print("first is third:",("False"))
