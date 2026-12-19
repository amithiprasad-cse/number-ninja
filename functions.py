###FUNCTIONS
# a = 121
# b = 345
# c = 786
# d = 565
# rev=0
# copy=a
# while a>0:
#     rev=rev*10+(a%10)
#     a = a//10
# print(rev)
# if copy==rev:
#     print("palindrome")
# else:
#     print("not a palindrome")
#the problem is we cannot use this code for multiple variables it can be only used for (a).

#solution to this problem is function and let's see the syntax

#inbuild functions
#eg= print(), input(), int(), float()

#user defined functions
# def hello():
#     print("hello how are you doing?")

# hello()   #function call and we can call it multiple times

# def palindrome(a):  #a is the parameter
#     copy = a
#     rev = 0 
#     while a>0:
#         rev=rev*10+(a%10)
#         a=a//10
#     if copy==rev:
#         print("palindrome number")
#     else:
#         print("not a palindrome")

# a = 121
# b = 235
# c = 781
# d = 565                                                          #(a) parameter is a variable
# palindrome(a)     #a is the argument                             #argument is value of that variable
# palindrome(b)                          
# palindrome(c)                          
# palindrome(d)                    


