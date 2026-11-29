

""" VARIABLES"""

kashish = "tanu"

CodingSchool = "students"#pascalcase

codingSchool = "students"#camelcase

coding_school = "students"#snakecase

a = 44
b = 34/5
v = 34j
print(type(a))
print(type(b))
print(type(v))

st='124374847 #%%&^*&(())'
print(type(st))

m = True

t = False

print(type(m))

"""STRING"""

a = "kashish"

print(a[5])

# for more than two words finding unicode we have to slices the everyword index
# a[start:stop+1:steps]

# a ="tanu code"
#     012345678 (space is also take index)
a = "tanu code"

print(a[0:4:1])
print(a[5:10:1]) #or
print(a[5::1]) # because two semi colon means defalut last end

"TYPE CONVERSION"
 # type conversion from string to integer. NOTE:whose value must be integer
a = "12"

a = int(a)

print(type(a))

# type conversion from integer to string
a = 32

a = str(a)
print(type(a))
 
"""INPUT AND OUTPUT IN PYTHON"""

name= "kashish"
age= "19"

print("my name is",name,"and my age is",age)#or 
print(f"my name is {name} and my age is {age}")

number="8957440910"
age=23

print(f"{number} and {age}")

"""OPERATORS"""

#LOGICAL OPERATORS
a=34
b=89

print(a+b)
print(a*b)
print(a/b)
print(a//b)#it will give integers value
print(a**2)#it will give the value of square of a
print(a%b)#it will give remainder
#NOTE: PYTHON FOLLOWS THE BODMAS RULE

#ASSIGNMENT OPERATORS
a=20
#COMPOUND ASSIGNMENT OPERATIONS

a=10 #print 10

a=a+20#after assigning new value of a it will print 20

a=a+10#futhermore assigning new value of a it will print 20+10=30

print(a)

#  NOT DOING LIKE THIS WILL USE (+=), (*=),(-=),(/=),(**=)
a=10
a+=20
a+=10
print(a)
#COMPARISON OPERATORS
a=19
c=45
print(a==c)
print(a!=c)
print(45<46)
print(45<=46)
print(23>21)
print(23>=21)
#LOGICAL OPERATORS
#AND, OR ,NOT
#AND OPREATION IF BOTH ARE TRUE THEN ONLY IT PRINT TRUE OTHERWISE FALSE
print(123>100 and 34>=23)#both are true so it will print true
print(123>200 and 34>=23)# one condition is right and second one is wrong so it will print false
#OR OPERATION IF ANY OF THE CONDITION IS RIGHT THEN IT WILL PRINT TRUE WHILE OTHERS ARE WRONG 
#NOT OPREATION REVERSE THE BOOLEAN VALUE 

print(not 12==12)

"""loops"""
for i in range(2,40):
    print(i)
for i in range (16,1,-1):
    print(i)
for i in range(-5,-15,-1):
    print(i) 
for i in range(-6,-22,-1):
    print(i)
for i in range(-12,-23,-2):
    print(i)  
    # lets print table of 5
    for i in range(5,51,5): 
       print(i)       
    # lets print the of 9
    for i in range(9,91,9):
        print(i)
a = "kashish"
for i in range(7):
    print(a[i])

#find the length of string
b="kashish jaiswal and tanu jaiswal"
print(len(b))
for i in range(len(b)):# len(b)=32
   print(b[i])

c="kashish is living in noida"
print(len(c))
for i in range(len(c)):
    print(c[i])

for i in c:
    print(i)  


# break continue and else
for i in range (1,33,2):
    if i==23:
        break
    else:
        print(i) # it will not give the result after the break

for i in range (2,7,1):
    if i==4:
        continue
    print(i) # it will give the result after miss the 4

for i in range (1,23):
    if i==43:
        print(" break statement is not executed")
        break
    print(i)
else:
    print("break statement is executed")  
    # relation between  break and else
    # when  break is going on else will  not execute visa versa

k= int(input(" please tell your number")) 
for i in range(k):
    print("hello world!")

p=int(input("please tell your number"))
for i in range(1,p+1):
    print(i)    

l= int(input("please tell your number"))
for i in range(l,0,-1):
    print(i)      
            

#""" while loop"""
#accept a number and print its every  digits in new line
a=234

while a>0:
    print(a%10)
    a=a//10

b = int(input("please tell your number"))

while b>0:
    print(b%10)
    b=b//10
#accept a number and print its reverse

    f=int(input(" please tell your number"))
    rev=0
    while f>0:
        rev = rev*10 + f%10
        f=f//10

print(rev)     

# check whether the number
# is pallindrmoic or not

j=int(input(" please tell your number"))
copy=0
rev=0
while j>0:
        rev = rev*10 + j%10
        j=j//10
if copy== rev:

    print(" number is pallindrome ")  

else:
    print("number is not pallindrome")




    
    



   