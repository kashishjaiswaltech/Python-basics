# data stucture is use when  we want to save the multiple values  in variable

""" LIST"""
# finding the largest number in given list
l= [2,3,9,5]
largest=l[0]
index=0

for i in range(len(l)):
    if l[i]>largest:
        largest=l[i]
        index=i

print(f" your largest number is {largest} at index {index}") 

# finding the second largest number in list
 
l=[23,45,65,35,89.9,67,43]

largest=l[i]
secLargest=l[i]
index1=largest
index2=secLargest

for i in range(len(l)):

    if l[i]>largest:
        secLargest=largest
        largest=l[i]
        index2=index1
        index1=i

    elif l[i]> secLargest:
        secLargest=l[i]
        index2=i
        print(f"your secLargest number is {secLargest}and its index is {index2}")  


# to check the list is sorted or not 

l=[2,3,4,5,6,7,8]   

for i in range(len(l)-1):
    if l[i] < l[i+1]:

        continue
        
    else:
        print("list is not sorted")
        break


else:
    print(" list is sorted")

"""TUPLES"""

a=(3,5,6,4,7)
print(type(a))

b=(1)
print(type(b))# it will give the result of integer

c=(1,)
print(type(c))# it willgive the result of tuple

# there are only two methods

# for indexing
a=(3,5,6,7,8,9)
index=a.index(6)
print(index)
# for counting

a=(3,4,5,6,6,8,6,6)
count=a.count(6)
print(count)

# tuple unpacking
a,b,c,d=(1,2,3,4)
print(c)

"""SETS"""
#sets have not index value 

a={1,2,3,4,51}
print(type(a))

# sets stores its value by hash value
a={2,3,5,4,8,"get"}
for i in a:
    print(i)

# it will give unordered output becuase hash value are unordered
a={1,2,3,4} 
#a.remove(2)
#a.pop()
a.clear()
print(a)   

a={2,4,6,8}
b={6,8,10,12}
#s=a.union(b)
#s=a|b
#s=a.intersection(b)
#s=a&(b)
#s=b-a
#s=a-b
#b-=a equal to b-a
#a-=b equal to a-b
#print(s)
"""DICTIONARY"""
a={1:"hello", 2:56} 
#1 is key and hello moreover 2 is key and 56 is value is value in dictionary there are pairs of key and values
#existing key is not mutable like 1 and 2 nevertheless value are mutable like hello and 56
# key is like index
# you have exess the value by key because key is index
print(a[1])
print(a[2])
#a.update({67:"tanu"}) updating
a[1]="hey"# updating
a[34]= 76 # creating
del a[1] # deleting
print(a)

a={2:"abc",3:"def",4:"ghi"}

for i in a:
    #print(i)# it will print only key 
    print(a[i]) # it will print the values  

# concept of  deep coping and shallow coping this is also for list , dictionary
a=[1,2,3,4,5]
b=a.copy()# it will not print the changed value of b by shollow coping other wise a will also change by changing in b

b[2]= 7

print(a)

# merging of two dictionary
d1={2:20,3:30,4:40,5:50}
d2={6:60,7:70,8:80,4:40}

for i in d2:
    d1[i]=d2[i]
print(d1)  

# sum of the values of dictionary

d1={5:40,6:48,7:56}
sum=0
for i in d1:
    sum=sum+d1[i]

print(sum)    
#count of every frequency in list

a=[1,1,1,1,2,2,2,3,3,3,3,4,4,4,5,5,5,6,6,6]

d={}
for i in a:
    if i in d.keys():
        d[i]+=1
    else:
        d[i]=1
print(d) 

#merging two dictionary with adding the common key values

d1={2:30,3:40,4:50,5:60,7:80}
d2={5:90,6:100,7:110,8:120}

for i in d2:
    if i in d1.keys():
      d1[i]+=d2[i]
else:
    d1[i] = d2[i]   

print(d1)


"""""EXCEPTION HANDLING"""

# other than syntax error , intentation error and tab error are called exceptions error 


f=int(input(" please tell your number"))
rev=0
while f>0:
        rev = rev*10 + f%10
        f=f//10

print(rev)     













        