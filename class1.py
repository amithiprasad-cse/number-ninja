#comments

# cjhcznc,global
# ddffhdjsss
# dhghdkssssssfff
# sfetyergh

# there are 3 ways using which we can write varb in python
# 1)  pascal case
# NumberOne = 1
# 2) camel case
# numberOne = 1
# 3) snake case
# number_one = 1

#type casting and type conversion

# age = 24 int
# age ="24" string

# 1) int()
# 2) str()
# 3) float()
# 4) bool()

# age = "24"
# print (type(age))
# age = int(age)
# print (type(age))

# alphabets cannot be changed, when float is written in string you cannot convert it into int but float can be converted into int

#anything can be converted into string

# j = 45.76
# a = str(j)

# a = 12.45
# b = 0
# c = 0.0
# d = "hello" 
# e = ""
# f = None

# print (bool(a))
# print (bool(b))
# print (bool(c))
# print (bool(d))
# print (bool(e))
# print (bool(f))

# ans=false
# 0
# 0.0
# False
# ""
# []
# ()
# {}
# none

#inputs and outputs

# age = 24
# name = "harsh"

# print("hello name your age is age") #in print statements you can only use datatypes

# print ("hello")
# print (name)
# print ("your age is")
# print (24)

#1st way of using varb inside a statement
# print ("hello",name,"your age is",age)

#2nd wat we can use a formatted string
# print(f"hello {name} your age is {age}")

#inputs 

#age = input("what is your age ? :-")
#to save response use varb

#print(f"how are you your age is {age}")

# operators
# +,-,*,/,//,%,**

# print (a+b)
# print (b-a)
# print (a*b)

# print (13.2*5)
# print (int(30/6))
# basic div will give you ans in float

# print (20//5)
# this will  automatically change your datatype to integer

# % -> this operator will give you remainder
# print (26%5) = 1

# print (12**2)= 144
# ** -> this operator is used for power caclulations


# take input of 3 no. - p,r and t and calculate their si also ci

# p = int(input("tell your principle amount :-"))
# r = float(input("tell your rate of interest :-"))
# t = int(input("tell your time in years :-"))
# # si = (p*r*t)/100
# # print (f"you si is {si}")
# ci= (p*((r/100)+1)**t)-p
# print (f"your ci is {ci}")

# assignment operators
# shorthand operators
# +=,-=,*=,/=,//=,%=,**=

# comparison operators
# comparison operator result will always be in boolean
# ==,!=,<,>,<=,>=

# ex: print(12==12.01)   False
# print(12==12)  true
# print (45!=34)  True
# print(5<5)    False
# print (5<=6)   True
# print (23!=23)   false


# a = 10
# b = 30
# c = 40
# d = 20
"""
# logical operators
# and, or, not
and operator
->all comparisons must be true, then only the result will be true
->if even a single comparisons is false whole result will be false
"""
#print(c>b and c>a and c>d)

# or operators
# out of all the comparisons if even a single comparison is true then the whole result will be true

#print(12 != 12 or 34 > 56 or 78 != 78 or 34 < 78)

"""
not operator
this operator converts true to false and false to true
"""

# print(12==12)  True
# print(not 12==12)  false

#ques
#print((not 12 != 45 or 12 == 34 or not bool(0)) or (23 == 23 and 45 != 34 and 34 > 89))

###### phase 2 ######

"""control flow statements
if else
loops
functions"""

#if else

"""age = int(input("tell your age :-"))

if age >= 18:
    print ("yes you can vote")
else:
    print ("no you cannot vote")"""
# you cannot write any condition infront of else and also you cannot write else without if

#take 2 inputs a and b and find the greater no.

"""a = int(input("enter 1st no.:-"))
b = int(input("enter 2nd no.:-"))

if a>b:
    print (f"{a} is greater than {b}")
else:
    print (f"{b} is greater than {a}")"""

#elif
"""a = int(input("enter 1st no.:-"))
b = int(input("enter 2nd no.:-"))

if a>b:
    print (f"{a} is greater than {b}")
elif b>a:
    print (f"{b} is greater than {a}")
else:
    print ("both the number are equal")"""


#10-> kurkure
#20-> choco bar
#100-> momos
#500-> party

# money = int(input("tell the note value :-"))

# if money == 10:
#     print("i will have kurkure")
# elif money == 20:
#     print("i will have chocobar")
# elif money == 100:
#     print("i will have momos")
# else:
#     print("i will host a party")

# a = int(input("enter 1st no.:-"))
# b = int(input("enter 2nd no.:-"))
# c = int(input("enter 3rd no.:-"))

# if a==b and b==c:
#     print("all numbers are equal")
# elif (a==b or b==c or a==c):
#     print("two numbers are equal")
# else:
#     print("no numbers are equal")

#gen = input("what is your gender (m or f) :-")

# if gen == "m":
#     print ("good morning sir")
# else:
#     print ("good morning mam")

"""print(ord("A")) or "a"
ord helps to tell unique codes
you can also tell for single digit number or single alphabet and also for emoji and special sign
capital letters = 65-90
small letters = 97-122"""

# gen = input("what is your gender (m or f) :-")

# if gen == "m" or gen == "M":
#      print ("good morning sir")
# elif gen == "f" or gen == "F":
#      print ("good morning mam")
# else:
#      print ("good morning LGBTQ")

# year = int(input("tell your year :-"))

# if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0):
#     print("leap year")
# else:
#     print("not a leap year")

##### membership operators
# in, not in


