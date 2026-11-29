k= int(input(" please tell your number")) 
for i in range(k):
    print("hello world!")

p=int(input("please tell your number"))
for i in range(1,p+1):
    print(i)    

l= int(input("please tell your number"))
for i in range(l,0,-1):
    print(i) 

# print for table
n=int(input("which table you want "))
for i in range(1,11):
    print(f"{n} * {i} = {n*i}")      

s= int(input("please tell your number"))
sum=0
for i in range (1,s+1):

    sum=sum + i

print(f"your sum is{sum}")
# factorial of a number
f = int(input("please tell your number"))
fact=1


for i in range(1,f+1):
    fact = fact*i

print(f"your factorial is{fact}")


# find the sum of even and odd number
 
n=int(input("please tell the number")) 
even=0
odd=0
for i in range(1,n+1):
  if i%2==0:
    even=even+i
else:
    odd=odd+i
print(f"your even and odd sum are {even},{odd}")   

# to find the factor of a number
D= int(input("which no factors you want"))

for i in range(1,D+1):
   if D%i==0:
       print(i)
#to print the number of factors of the number 
f=int(input("please enter the number"))
sum=0
for i in range(1,f+1):
    if f%i==0:
        sum+=1
print(f"factors are {sum}")    
# check wether the number is perfact or not
# sum of factors of the number is equal to itself number 
# ex= 1+2+3=6


p=int(input("check your number perfact number factors"))

for i in range(1,p):# we have not taken p+1 becuase it will print also the number
    if p%i==0:
        print(i)

g=int(input("check your number is perfact or not"))
sum=0
for i in range (1,g+1):
    if g%i==0:
        sum=sum+i
if sum==n:
    print("your number if perfact") 
else:
    print(" your numberis not perfact") 
# wap to check whether the number is prime or not

c=int(input("check your number is prime or not"))
count=0
for i in range(1,c+1):
    if c%i==0:
      count=count+i
if count==2:
    print("number is prime") 
else:
    print("number is not prime ")   
# reverse of the string
a="kashish"   
b=""
for i in range(len(a)-1,-1,-1):
    b=b+a[i]
print(b) 

# check whether the number is palindrome or not
if b==a:

    print("your string is palindrome")
else:
    print("your string is not palindrome")
# find the number of characters in strings
a="@#4%67*%8$7#5^(^)"  
char=0
dig=0
spchr=0

for i in a:
    if i.isdigit():
        dig+=1

    elif i.isalpha():
        char+=1

    else:
        spchr+=1
print(f"your digit are{dig}\nyour aplhabets are{char}\nyour special characters are{spchr}") 


        







         
        







       




