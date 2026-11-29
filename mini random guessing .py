import random


num=random.randint(1,10)

tries=0

while True:

    guess= int(input(" please guess your number betwwen 1 and 10 :-"))

    if num==guess:
     tries+=1
     print(f" your are right  guessed the number is {tries} tries")
     break

    elif num<=guess:
      
      print(" go litttle lower")
      tries+=1

    elif num>=guess:
      
      print(" go little higher") 
      tries+=1 

    else:
     
     print("sorry your are wrong")
     tries+=1

import random

num=random.randint(5,25)
tries=0

while True:

   guess=int(input("please guess the number between 5 and 25:-"))

   if num==guess:
    tries+=1
    print(f"you guessed right and tries are{tries}")
    break

   elif num<guess:
     print(" go little lower")
     tries+=1

   elif num>guess:

     print("go little higher")  

     tries+=1

   else:
     print(" sorry! your are wrong")
     tries+=1

import random
num=random.randint(3,30)

tries=0

while True:
 guess=int(input("please guess the number between 3 and 30 :-"))

 if num==guess:
  tries+=1
  print(f"you guessed right and tries are {tries}")
  break

 elif num<=guess:
  print("go little lower")  
  tries+=1
  

 elif num>=guess:
  print("go little higher")  
  tries+=1

 else:
  print("sorry you are wrong")  
  tries+=1