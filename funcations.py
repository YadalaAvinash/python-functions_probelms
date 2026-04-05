
def funcation():  # funcation createion
    print("Hello Avinash..")
funcation()  # funcation call
print( )

def addsum(a,b):  # funcation with parameters  a,b
    print(a+b)
addsum(10,20)  # parameter values
print()

def sum(c,d):   # parameters with c,d and return statements
    return c+d
result=sum(20,30)  # create variable  
print(result)     # printing result
print()

def arugments(name="PYTHON"):   # defalut Arugments
    print("Hello",name)
arugments()
print()


def keywordarugments(name,age):
    return f"{name}"  # return statements
    return f"{age}"  # return statements
key=keywordarugments(name="PYTHON DEVELOPER",age=20)  # keyword arugments
print(key)
print()

def total(**numbers):
    print(numbers)
total(name="DSA",age=20)
print()

square = lambda x: x + x
print(square(5))

add=lambda b:n-b
print(add(5))


# probelm solving from here ok 

#1. Write a function to return the square of a number
def square(n):
    return n*n
number=square(5)
print(number)

# 2.Write a function to check whether a number is even or odd
def evenodd(num):
    if num%2==0:
        print("Even")
    else:
        print("Odd")
evenodd(18)

# 3.Write a function to find the sum of two numbers
def sumdigit(digit):
    sum=0
    for i in range(digit):
        sum=sum+i
    print(sum)
sumdigit(5)

