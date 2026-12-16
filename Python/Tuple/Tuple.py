# ===========1======================
my_tuple= (4,7,9)
print(my_tuple)

# ==============2================

colors =("red" , "blue","green", "yellow")
print(colors[0])
print(colors[-1])


# ============3=====================

numbers = (12,5,8,20,3)
print(numbers[1])


# ===============4====================

fruits= ("apple", "mango", "pear")
fruit ="mango"
print(fruit in fruits)



# ==================5===================

numbers = (2, 4, 6, 8, 10, 12)
print(numbers[1:4])


# =======6=================
a=(1,3,5)
b =(2,4)

print(a+b)



# =============7========
number= ("ha","ho")
print(number*3)

# =========8==========

w=(5, 2, 5, 7, 5, 9)
number=5
result = w.count(number)
print(result)


# ===========9=============

b= (14,3,9,6)
print(max(b))
print(min(b))
print(sum(b))



# =============10=============
intro =("Mina", 21, "Pune") 
print(intro[0])
print(intro[1])
print(intro[2])


# ============11================
a=(3, 6, 9, 12, 15)
print(a[::-1])


# ===========12====================
num=(10,20,30,40,50)
print(num[0])
print(list(num[1:4]))
print(num[4])


# =============13=================

num=(8, 4, 6, 4, 2)
print(num.index(4))

# =============14================
num= (5, 10, 15, 20) 
new_list = list(num)
new_list.append(25)

new_tuple= tuple(new_list)
print(new_tuple)

# orrrr
num = (5, 10, 15, 20)

num = list(num)
num += [25]

print(tuple(num))


# =============15================
a = 7
b = 12

a, b = b, a

print(a)
print(b)































