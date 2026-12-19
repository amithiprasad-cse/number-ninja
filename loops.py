#control flow statements - LOOPS

# two types of loops
#1) for loop
#2) while loop

#### FOR LOOP ####

# range
"""range(,,)
not necessary to give start stop and step altoghter you can only provide stop also
start = 0 by default
# a thing on which we can run a loop is called iterative
# in means we can iterate over it
pass ->  when we dont't want to write any statement in the loop body we can use pass
"""

# a = range(10,20)

# for var in a:
#     print(var) #because of slicing it will print 10 to 19

#instead of var we can write any name or anything which you want to print them in cretain range

# for i in range(1,1001):
#     print("harsh")

# 20-> 70
# -20-> 20
# 80 -> -50

# for i in range(20,71):
#     print(i)

# for i in range(-20,21):
#     print(i)

# for i in range(80,-51,-1):
#     print(i)

#print the table of 5
# for i in range(5,51,5):
#     print(i)

# for i in range(7,71,7):
#     print(i)

# for i in range(35,351,35):
#     print(i)

# a =int(input("tell your number :-"))
# for i in range(a,a*10+1,a):
#     print(i)

#strong number
# ex= 145
# 1!    4!    5! = 1+24+120=145


### questions ###
#q1
# n = int(input("tell your number :-"))

# for i in range(n):
#     print("hello world")

#q2
# n = int(input("enter the number :-"))

# for i in range(1,n+1):
#     print(i)

#q3
# n = int(input("enter the number :-"))

# for i in range(n,0,-1):
#     print(i)

#q4
# n = int(input("tell your number:- "))

# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")

#q5
# n = int(input("tell your number:- "))
# sum = 0

# for i in range(1,n+1):
#     sum = sum+i

# print(f"your sum till {n} is {sum}")

#q6
# n = int(input("enter the number:- "))
# fact = 1

# for i in range(1, n + 1):
#     fact = fact * i

# print(f"your factorial of {n} is {fact}")

#q7
# n = int(input("enter the number ="))

# odd_sum=0
# even_sum=0
# for i in range(1,n+1):
#     if i % 2 == 0:
#         even_sum = even_sum+i
#     else:
#         odd_sum = odd_sum+i

# print(f"your even sum is {even_sum} and your odd sum is {odd_sum}")

#q8
# n = int(input("enter the number:- "))

# for i in range(1,n+1):
#     if i%3==0 or i%5==0:
#         print(i)

#q9
# n = int(input("enter the number="))

# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

#q10
# n = int(input("tell your number:- "))
# sum = 0

# for i in range(1,n//2+1):
#     if n%i == 0:
#         sum = sum+i

# print(f"your sum is {sum}")

#q11
# n = int(input("tell your number:- "))
# sum = 0 

# for i in range(1,n//2+1):
#     if n%i == 0:
#         sum  = sum+i

# if sum == n:
#     print("perfect number")
# else:
#     print("not a perfect number")

######### perfect no.- 6->factors 1,2,3 except the no. itself-> 1+2+3=6 #########

#q12
#prime no. ques
#approach 1

# n = int(input("tell your number:- "))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         count = count + 1

# if count == 2:
#     print("prime number")
# else:
#     print("composite number")


##approach 2
# n = int(input("please tell your number :- "))
# for i in range(2,n//2+1):
#     if n%i == 0:
#         print("your number is composite")
#         break
# else:
#   print("your number is prime")


#hcf of 2 numbers
#q13
# a = int(input("please tell your first number:- "))
# b = int(input("please tell your second number:- "))
# if a>b:
#     for i in range(b,0,-1):
#         if a%i == 0 and b%i == 0:
#             print(f"HCF is {i}")
#             break
# else:
#     for i in range(a,0,-1):
#         if a%i == 0 and b%i == 0:
#             print(f"HCF is {i}")
#             break

#LCM of 2 numbers
#q14
# a = int(input("please tell your first number:- "))
# b = int(input("please tell your second number:- "))

# if a>b:
#     for i in range(1,a+1):
#         if a*i%b == 0:
#             print(f"LCM is {a*i}")
#             break
# else:
#    for i in range(1,b+1):
#            if b*i%a == 0:
#                print(f"LCM is {b*i}")
#                break 


#while loop
# n = int(input("please tell your number :-"))
# n = abs(n)   #negative becomes positive
# while n>0:
#     print(n%10)
#     n = n//10

# sum of all the digits
# n = int(input("please tell your number :-"))
# sum = 0
# while n>0:
#     sum = sum+(n%10)
#     n = n//10
# print(f"sum is {sum}")


#print the number in reverse order

# n = int(input("please tell your number :-"))
# copy = n
# rev = 0

# while n>0:
#     rev = rev*10+(n%10)
#     n = n//10
# print (rev)
# if copy == rev:
#   print("palindrome number")
# else:
#   print("not a palindrome")


#strong number
#145 = 1! +4! +5! = 145

# n = int(input("tell your number :-"))
# copy = n
# sum = 0 

# while n>0:
#     z = n%10
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact*i

#     sum = sum + fact

#     n = n//10
# if copy == sum:
#     print("your number is strong")
# else:
#     print("not a strong number!")

#find all the digits that are prime in a number
# n = int(input("tell your number:- "))
# while n>0:
#     z = n%10
#     if z==3 or z==2 or z==5 or z==7:
#         print(z)
#     n = n//10

#find all the prime numbers in a range from 1 - n
# a = int(input("tell your range:- "))
# for j in range(2,a+1):
#     n = j
#     for i in range(2,n//2+1):
#         if n%i == 0:
            
#             break
#     else:
#         print(n)

#print all the strong number in a range (1-n)   
# a = int(input("tell your range:- "))
# for j in range(1,a+1):

#     n = j
#     copy=n
#     sum = 0
#     while n>0:
#         z = n%10
#         fact = 1
#         for i in range(1,z+1):
#             fact = fact*i
#         sum = sum+fact
#         n=n//10
#     if sum==copy:
#         print(copy)
    
