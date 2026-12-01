# #object oriented programming
# #programming is object oriented
# #object will belong to a class and it
#
# class person():
#     pass
#
# p1= person() #instence of the class
# p1.firstname="Thansuh"
# p1.lastname="vs"
# p1.age=21
# print(p1.firstname)
# print(p1.lastname)
# print(p1.age)
#
# p2= person() #instence of the class
# p2.firstname="Meghana"
# p2.lastname='K'
# p2.age=22
# print(p2.firstname)
# print(p2.lastname)
# print(p2.age)
#
#
# p3= person() #instence of the class
# p3.firstname='machi'
# p3.lastname='K'
# p3.age=22
# print(p3.firstname)
# print(p3.lastname)
# print(p3.age)
#
#
#
# class human():
#     def __init__(self,firstname,lastname,age): #self is the object instance of the class
#         print("Constracter calling")
#         self.firstname=firstname
#         self.lastname=lastname
#         self.age=age
#
#
# p1= human("Thansuh","vs",21)
# print(p1.firstname)
# print(p1.lastname)
# print(p1.age)
#
# p2= human("Meghana","K",22)
# print(p2.firstname)
# print(p2.lastname)
# print(p2.age)
#
# p3= human("machi","K",22)
# print(p3.firstname)
# print(p3.lastname)
# print(p3.age)
# from assignment3 import name


#
# # CREATE A CLASS LAPTOP WITH ATTRIBUTE BRAND RAM, PRIZE
# # AND DISPLAY WHOSE LAPTOP PRIZE IS HIGHER
# #
# #
# CREATE A CLASS MOVIE WITH ATTRIBUTES NAME , HERO , RATING
# CREATE 3 OBJECTES TO DISPLAY THE MOVIE DISCRIPTION
# #
# #
# # CREATE A CLASS VEHICAL WITH 3 ATTRIBUTES
# # CREATE 3 OBJECTES TO DISPLAY THE VEHICAL DISCRIPTION
#
#
# class laptop():
#     def __init__(self,brand,ram,prize):
#         self.brand=brand
#         self.ram=ram
#         self.prize=prize
#
# l1=laptop('hp','8 gb',50000)
# l2=laptop('dell','12 gb',60000)
# l3=laptop('acer','12 gb',70000)
#
# if l1.prize > l2.prize or l1.prize > l3.prize:
#     print("hp is more expensive")
# elif l2.prize > l1.prize or l2.prize > l3.prize:
#     print("dell is more expensive")
# else:
# #     print("acer is more expensive")
#
#
# class Movie():
#     def __init__(self,name,hero,rating):
#         self.name=name
#         self.hero=hero
#         self.rating=rating
#
#     def movie_details(self):
#         print(self.name)
#         print(self.hero)
#         print(self.rating)
#
# m1=Movie("KGF","Yash",9.0)
# m2=Movie("Kantara","Rishab",9.1)
# m3=Movie("Charli","Rakshit",9.2)
#
# print(m1.movie_details())
# print(m2.movie_details())
# #print(m3.movie_details())
#
# class Vehicle():
#
#      def __init__(self,brand,model,year):
#          self.brand=brand
#          self.model=model
#          self.year=year
#
#      def vehicle_details(self):
#          print(self.brand)
#          print(self.model)
#          print(self.year)
#
# v1=Vehicle('TVS','Ntorq',99999)
# v2=Vehicle('Honda','Sport',90909)
# v3=Vehicle('Royal','Interceptor',9898980)
#
#
# print(v1.vehicle_details())
# print(v2.vehicle_details())
# print(v3.vehicle_details())
#
#
#
# class person:
#     def __init__(self, fname, lname):
#         self.fname = fname
#         self.lname = lname
#
#     def get_person_details(self):
#         return f"{self.fname} {self.lname}"
#
#
# class employee(person):
#     def __init__(self, fname, lname, college, location):
#         super().__init__(fname, lname)
#         self.college = college
#         self.location = location
#
#     def get_employee_details(self):
#         print(f"{self.fname} {self.lname} is working in {self.college} which is located in {self.location}")
#
#
# class teacher(employee):
#     def __init__(self, fname, lname, college, location, department):
#         super().__init__(fname, lname, college, location)
#         self.department = department
#
#     def subjects(self, *subjects):
#         for subject in subjects:
#             print(f"{self.fname} teaches {subject}")
#
#
# # Creating an object
# t1 = teacher("Chinmay", "CS", "KLE", "Hubli", "MCA")
#
# print(t1.get_person_details())
# t1.get_employee_details()
# t1.subjects("Python", "Java", "SQL")

#create an hirearchy for online shop application this should have
#1.user class
#2.customer inherits from user
#3.premium customer inherits from customer  use appropriate variables,attributes

# 1
# class user ():
#     def __init__(self,item,price):
#         self.item=item
#         self.price=price
#
#     def details_of_item(self):
#         print(f"The item name is {self.item} and its price is {self.price}")
#
# class customer(user):
#     def __init__(self,item,price,color):
#         super().__init__(item,price)
#         self.color=color
#     def get_details_of_item(self):
#         print(f"The item name is {self.item} and its price is {self.price} and its color is {self.color}")
#
# class premium_customer(customer):
#     def __init__(self,item,price,color,delevery_date):
#         super().__init__(item,price,color)
#         self.delevery_date = delevery_date
#
#     def delevery_details(self):
#         print(f'The item name is {self.item} and its price is {self.price} and it delevery on {self.delevery_date}')
#
#
# u1 = premium_customer("book",40,'red','2nd december')
# print(u1.delevery_details())

#create an hirearchy for hospital
#1.person class
#2.doctor inherits from person
#3.surgeon inherits from doctor
#
# class person1:
#     def __init__(self, patient_name, age, disease):
#         self.patient_name = patient_name
#         self.age = age
#         self.disease = disease
#
#     def details(self):
#         print(f"Patient name: {self.patient_name}")
#         print(f"Age: {self.age}")
#         print(f"Disease: {self.disease}")
#
#
# class doctor(person1):
#     def __init__(self, patient_name, age, disease, prescription):
#         super().__init__(patient_name, age, disease)
#         self.prescription = prescription
#
#     def doctor_details(self):
#         self.details()
#         print(f"Prescription: {self.prescription}")
#
#
# class surgeon(doctor):
#     def __init__(self, patient_name, age, disease, prescription, action):
#         super().__init__(patient_name, age, disease, prescription)
#         self.action = action
#
#     def surgeon_details(self):
#         self.doctor_details()
#         print(f"Action: {self.action}")
#
#
# P1 = surgeon("Chaithanya", 23, "Cold", "Medicine", "Taking rest")
#
# P1.surgeon_details()


#from abc import abstractmethod
#from tkinter import Button

# # Polymorphism
# # Poly means many -> morphism means forms

# IN python Polymorphism means same method name to perform different operation depending on the object
#
# # One object having many forms
# # Inheritance

# # overriding -> when child is its own implementation of a method that is already available in parent class
# class Bank():
#
#     def calculate_interest(self,loan_amount):
#         return loan_amount*0.7
#
# class HDFC(Bank):
#     def calculate_interest(self,loan_amount):
#         return loan_amount*0.9
#
# class SBI(Bank):
#     def calculate_interest(self,loan_amount):
#         return loan_amount*1.1
#
# class Axis(Bank):
#     def calculate_interest(self,loan_amount):
#         return loan_amount*1.5
#
# b1=SBI()
# print(b1.calculate_interest(1000000))
#
#
# # Method Overloading
#
# class Bank:
#
#     def calculate_interest(self, loan_amount):
#         return loan_amount * 0.7
#
#
# class HDFC(Bank):
#     def calculate_interest(self, loan_amount):
#         return loan_amount * 0.9
#
#
# class SBI(Bank):
#     def calculate_interest(self, loan_amount):
#         return loan_amount * 1.1
#
#
# class Axis(Bank):
#     def calculate_interest(self, loan_amount):
#         return loan_amount * 1.5
#
#
# b1 = SBI()
# print(b1.calculate_interest(1000000))
# #
# # class amount():
# #     def calculate_interest(self,cash_amount):
# #         return cash_amount + 0.5
# #
# # class online(amount):
# #     def calculate_interest(self,cash_online):
# #         return cash_online + 0.8
# #
# # class offline(amount):
# #     def calculate_interest(self,cash_offline):
# #         return cash_offline - 0.8
# #
# # b1 = online()
# # print(b1.cash_interesr(1000000))
#
# class Google():
#     def search(self):
#         print("Google search")
#
# class Amazon():
#     def search(self):
#         print("Sarching in Amazon")
#
# class Flipkart(Google,Amazon):
#     # def search(self):
#     #     print("Flipkart search")
#
#     def shopping_cart(self,*items):     # -> inheritance polymorphism
#         cart=[]
#         for item in items:
#             cart.append(item)

#
# # Abstract

# Hiding the implementation and showing the functionality
# Large chunk of program is divided into smaller units in reduce the complexity
# In java abstraction achieved through interface , abstract classes

# Interface consist of abstract methods
# abstract method means -> which consists only the definition and no body
# concrete method -> which will have the definition and body as well

# abstract method
# def click_button():
#  pass

# concrete method
# def click_button():
    # navigate to button
    # and then on click on button

# In python we can abstraction using absract classes
#
# from abc import ABC, abstractmethod
#
# class button(ABC):
#     @abstractmethod
#     def click_button(self):
#         pass
#
#     def button_status(self):
#         print("Button clicked")
#
# class Radio_Button(Button):
#
#     def click_button(self):
#         print("Radio button clicked")

#
# from button_functionality import Radio_Button
#
# rb = Radio_Button()
#
# rb.click_button()
# rb.button_status()

# Encapsulation
# Providing security to the data by binding the data and methods together
# getters and setters to the data for which security is provided

# when you prefix a variable with __ -> NameMangling
# _ClassName will be provided internally
# Eg -> __account_name -> _Bank__account_name (Name Manling)
#
# class Bank():
#
#     def __init__(self):
#         self.__account_name='Chinmay' # prefix a __before a variable its private
#         self._name='xxxx'# weak private
#
#         # getter
#         def get_account_holder_name(self):
#             return f"The account holder name is {self.__account_name}"
#
#         # setter
#         def __get_account_holder_name(self,newname,otp):
#             if otp==9019:
#                 self.account_holder_name=newname
#             else:
#                 raise Exception("Unauthorized Access!!!")
#
# print(b.get_account_holder_name())
# b.set_account_holder_name("Chinmay s",9019)

#print(b.account_holder_name)
#
# class Student():
#     def __init__(self,studentname,marks):
#         self.studentname=studentname
#         self.__totalmarks=marks
#
#     def get_student_total_marks(self):
#         return f"The total marks of {self.studentname} is {self.__totalmarks}."
#
#     def set_student_marks(self,new_total,admin):
#         if admin=='macchi':
#             self.__totalmarks=new_total
#         else:
#             raise Exception("unauthorized to change")
#
# s=Student('Chinmay',500)
# print(s.get_student_total_marks())
#
# # Property decorater
#
#
# class College():
#
#     def __init__(self,collegename):
#         self.collegename=collegename
#
#     @property
#     def get__college_name(self):
#         print(f"The college name is {self.collegename}")
#
#     @get__college_name.getter
#     def get__college_name(self):
#         return self.collegename
#
#     @get__college_name.setter
#     def get__college_name(self,new_college):
#         if type(new_college)==int:
#             raise Exception("Invalid College Name!!!")
#         else:
#             self.collegename=new_college
#
# c=College('KLE')
# print(c.get__college_name)

# Magic methods implementation in classes

# Magic methods are called as dunder methods, It is prefixed

class Person():

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # def person_details(self):
         #return {self.name} is {self.age}
    def __str__(self):
        return f'{self.name} is {self.age} years old'

e=Person("chinnu",24)
#print(person_details())
print(e)

class Number():

    def __init__(self,num):
        self.num = num

    def __add__(self,other): # Other instance of the class
        return self.num+other.num

n1=Number(5)
n2=Number(6)
print(n1+n2)


#__eq__ . __gt__ , __lt__

class Number():

    def __init__(self,num):
        self.num = num

    def __eq__(self,other):
        return self.num==other.num

    def __gt__(self,other):
        return self.num>other.num

n1=Number(5)
n2=Number(6)

print(n1==n2)
print(n1>n2)

class Bus_ticket():

    def __init__(self,price):
        self.price = price

    def __eq__(self,other):
        return self.price==other.price

    def __gt__(self,other):
        return self.price>other.price

    def __lt__(self,other):
        return self.price<other.price

vrl=Bus_ticket(500)
srs=Bus_ticket(200)
print(vrl==srs)
print(vrl>srs)

# __bool__

#__len__ and __call__

class Student():

    def __init__(self,student_list):
        self.student_list = student_list

    def __len__(self):
        return len(self.student_list)

    def __call__(self,*args,**kwargs):
        return sorted(self.student_list)

    def __getitem__(self,item):
        return self.student_list[item]

    def __setitem__(self,key,value):
        self.student_list[key]=[value]

s1=Student(['chinmay','tanusha','dhanusha'])
print(len(s1))

print(s1())
print(s1[2])
#
# s1[2]='nitya'
# print(s1())

