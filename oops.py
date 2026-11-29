"""OOPS"""
"class"

class Factory:
    a=12# attribute:- variable in class

    def hello(self):# method:- fuction in class

        print("how are you")

    print(" hello how are you i am getting initialized") 

print(Factory().a) 
Factory().hello()  

"object"

#calling the class in variable

obj=Factory()

print(obj.a)
obj.hello()


"""constructor"""

# a contructor is the method that runs automatically when we call the class and this consturcture function will target the object location

# to target the objects location we use self keyword

class Factory:
    def __init__(self , material,zips,pockets):
        # self target the location of reebok(objects)
        self.material=material
        self.zips=zips
        self.pockets=pockets

    def show(self):
        print(f" your object details are {self.material},{self.zips},{self.pockets}")   


reebok=Factory("leather",4,3 )
campus=Factory("polyster",2,4)
print(reebok.pockets)# this is for print the attribute(variables)
print(campus.material)

reebok.show()# this is for print the method(fuction)

"""Types of attribute"""


class Animal:
    name="tiger"# class attribute

    def __init__(self,age):
        self.age=age  #instance attribute
obj=Animal("34") 
print(obj.age)

"""Types of methods"""

class flower:
    def __init__(self,colour):
        self.colour=colour
    def show(self):# instance method  
        print(f"the colour of flower is {self.colour}")


    @classmethod
    def hello(cls):# class method
    #(cls) target the loctaion of class while (self ) target the location of object 
       print(" hey I am kashish what about you ")
    @staticmethod
    def static():# static method nethier target the class loaction nor object loaction it  just use for the situation need
                 # NOTE:- dont use def static() without decorate the @staticmethod on upper line
       print(" hey please don't let the cat out of the bag ")

obj=flower("orange")


obj.show()
obj.hello()
obj.static()

"""Syntax of inheritance"""   
class uttarpradesh: # parent class/ super class
    a="hello i am the attribute metioned inside the uttarpradesh "   
    def hello(self):
        print("hello I am the method inside the uttarpadesh") 

class gonda(uttarpradesh):  # child class/ sub class
      pass    

obj1=uttarpradesh()
obj2=gonda()

print(obj1.a)
print(obj2.a)
obj1.hello()
obj2.hello()

"""Constructor in inheritance"""

# it will take the constructor power from super class or parent class to child class or sub class

# MULTI LEVEL INHERITANCE

class Factory:
    def __init__(self,material,zips):
        self.material=material
        self.zips=zips
    def show(self):
      print(f"the material is {self.material},{self.zips}")  
class Bhopal(Factory):
    def __init__(self, material, zips,color):
        super().__init__(material, zips)
        self.color=color
    def show(self):
      print(f"the material is {self.material},{self.zips},{self.color}")  
class Pune(Bhopal):
    def __init__(self, material, zips,color,pockets):
        super().__init__(material, zips,color) 
        self.pockets=pockets

    def show(self):
      print(f"the material is {self.material} zips are {self.zips},{self.color},{self.pockets}") 

obj1=Factory("cotton",4)
obj2=Bhopal("silk",4,"blue")
obj3=Pune("polyster",3,"pink",4)   

obj3.show()

"""polymorphism"""

# there are two ways in python nevertheless it is 3 types in other language
#METHOD OVERLOADING
#NOTE:-THIS METHOD OVERLOADING IS WORK WHEN THE CLASS ARE IN INHERITANCE
#In this method the child class overload to parent class and to print method show child class will print in terminal
class Animal:
    def show(self):
        print("hey myself kashish jaiswal and i am learning python")

class Human(Animal):
    def show(self):
        print("hello I am kashish jaiswal and learning python language") 

obj=Human()
obj.show()

#DUCK METHOD
# in this method obj is different for everyclass then time of calling the method that method print which obj is 
# FOR DUCK METHOD IN HARERITANCE NOT REQUIRED
class Animal:
    def show(self):
        print("hey I am here what happen?")

class Human:
    def show(self):
        print("hey I am here ")  

obj1=Animal() 
obj2=Human()  

obj1.show() 


"""ENCAPSULATION """
# means it is defined as the wrapping up of data under a single unit
# used to HOW PUBLIC , PROTECT AND PRIVATE YOUR DATA

class Factory:
    __a="Pune"
    #def __show(self):
        #print("hello I  am pune factory")

#class Bhopal(Factory):
    #def show2(self):
        #print(super().__a)

#obj1=Bhopal()
#obj1.show2()

#obj.__show()
#obj.__a
    def show(self):
        print(Factory.__a)

obj=Factory()      
obj.show() 
   
"""ABSTRACTION """
# abstraction does not exist in python but we can achieve it using a library we will see what library later
# abstraction is used to simplyfing complex systems by focusing on essentialfeatures and hiding unnecessry
#details
#abstract classes are classes that contains one or more abstract method
# a method that is defined but not implement in the abstract class subclass must providethe implemention

from abc import ABC, abstractmethod# this is library


class Abstract(ABC):
    @abstractmethod
    def perimeter(self):
        pass

    @abstractmethod

    def area(self):
        pass


class Square(Abstract):
    def __init__(self,side):
        self.side=side
    def perimeter(self):
        print(" now print the AREA")

    def area(self):
        print(" now print the AREA")       

class Circle(Abstract):
    def __init__(self,radius):
        self.radius=radius

    def perimeter(self):
        print(" now print the CIRCLE")

    def area(self):
        print(" now print the CIRCLE")   


obj=Circle(7)# can't intantiate abstract class circle without an implemention for abstract method area and perimeter
obj1=Square(9)# can't intantiate abstract class square without an implemention for abstract method area and perimeter

obj.perimeter()
obj1.area()

"""DUNDER METHOD"""
# dunder method are special method in python that start abd end with double underscore like __init__,__str__,_add_.etc
# they aitomaticlly get called when you perform certain action on an object
#they help you to customize behaviour of your class and make your class oc=bject behave like inbuilt data types (like string,lists ,etc)

class Animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        #print(f"hello how are you and your name is {self.name}") 
        return f"hello how are you and your name is {self.name}"# this is dunder method
    
    def __add__(self, other):
        return f"the sum of the ages are {self.age + other.age}"
obj=Animal("tiger",34)  
obj1=Animal("lion",23)
print(obj)
print(obj+obj1)
# without dunder method this print the loction of the object only
        
# in dunder method you have to just print the obj and it will print the  things in method you have written and location also        
"""DECORATOR"""
# A DECORATOR IS THE JUST FUNCTION THAT MODIFIES ANOTHER FUCTION WITHOUT CHANGING ITS ACTUAL CODE
def decorator(func):
   def wrapper(a,b):# we can use any name instead of wrapper
       print("the additon of two numbers are")# it will print before the function
       func(a,b)
       print("thankyou I hope you liked it ")# it will print after the function
   return wrapper

@decorator# we can use any name instead of decorator
def addition(a,b):
    print(f"your total sum is {a+b}")

addition(3,5)       