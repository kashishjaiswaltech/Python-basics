" function"
# function is a reusble code into a python that can be executed by calling the fuction name .this helps avoid repition and makes program  modular and  readable

def hello():

    print(" this is function that i am using in hello")

hello()   

# the things you accept is parameters:- (a,b)
# the thing you provide is arguments:- (9,8)

# there are 3 types of arguments

#positional arguments

def sum(a,b):

    print(f" the sum of two numbers {a + b}")

sum(9,8)
sum(6,5)    


# default arguments

# if one value is assing and other is not assing and replace the assigned value then code will also execute

def sum(a,b=32):
    print(f"the sum of the numbers is {a+b}")

sum (12)
sum (13,45)

# keyword arguments

def hello(name,age):
    print(f" your name is {name}\nyour age is {age}")

hello( name="kashish", age=19)    
# check whether the  string is pallindrome or not

def pallindrome(st):

    rev=""
    for i in range(len(st)-1,-1,-1):

        rev=rev+st[i]
    if rev==st:
        print("pallindrome")  
    else:
        print("not a pallindrome")

pallindrome(" kashish is learning python language") 
pallindrome("kanak")
pallindrome("naman")

# return

def hello():
     return "hello how are you!"

print(hello())
    