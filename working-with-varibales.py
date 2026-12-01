#variable -> which can store the value
name = "Chinmay"

#identifier -> is name given in variable,integer,float
name = "Chinmay"

#datatypes

name ="Chinmay" #variable which is having string values # string literal

age =21 #variable which is having integer value # integer literal

marks = 70.5 # variable which is having floating value #float literal

x=True
y=False #variable which is having boolien valus #boolen literal

z = None #variable which is having spacial literal

#print(help(type))

#multiple variable assignment
a,b,c,d = 2,4,6,7

print(a,b,c,d)

#multiline assignment
message = """ 
Hi Bro
Welcome python full stack devops 
"""
print(message)

#input and output
#output -> print()
#print() -> print the content in the console -> output stream
print(name)
print(age)
print(marks)

#type() -> give datatype of the variable

print(type(name))
print(type(age))
print(type(marks))
print(type(x))
print(type(z))

#memory management

x= 10

#id built in function

print(id(x))

a = 10
print(id(a))

x , a = 15, 20
print(id(x))
print(id(a))


#input statement
#name=input("Enter the name")
print( "the name is ",name ,end=">>")#->it recieve the input form the user
print("Chinmay","HI","helo", sep="--")

#Formated String

print(f"The name is {name} the age is {a}")
print("The name is {name} the age is {a}" .format(name="chinmay",a=21))
print("The name is {name} the age is {a}" .format(name="chinmay",a=21))
print("My name is {name} and my age is {a}" .format(name="ddff",a=44))

#

#Type casting
#-> conversion one data type to another

#implicit type casting
#explicit type casting

var=10#

#explicit type casting

number='10'
print(type(number))

number=(int(number))
print(type(number))

x='True'
x=bool(x)
print(type(x))

# operators

# arithemetic operators

print(10+2)
print(10-2)
print(10*2)
print(10/2)

print(10//2) #floor division

print(10%2) #  modulus operator

#comparison operators

# >, < , == , >= ,<=

x=10
y=5

print(x>y)
print(x<y)
print(x>=y)
print(x<=y)
print(x==y)

# logical operators

# and , or , not

print(x and y)
print(x or y)
print(not x)

#Assignment operators

name='chinnu'

a=5

a=a+5
a+=5
print(a)

# identify operators

# is , is not

x=10
y=x

print(x is y)# memory address is checked
print(x==y)#value is compared

# identify vs equality

print(x is not y)

# membership operatars
# in , not in

name='chinmay'

print("c" in name)
print("m" in name)

print("a" not in name)


