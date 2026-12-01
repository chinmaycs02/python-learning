# conditional statements
import code

# code flow is going to work on certain conditions

# if , elif, else

# syntax

# if condition.....condition
 #   // code
# elif condition:
#    //code
# elif condition:
#   //code
#else:
#   //code

name="chinnu"

if name=="chinnu":
    print("name is matching")
else:
    print("name is not matching")

number=0

if number>0:
    print("number is positive")
else:
    print("number is negative")

if number>0:
    print("number is positive")
elif number:
    print("number is negative")
else:
    print("Enter number than zero !!!")



name="Sirisha"

if name=="Sirisha":
    print("woking in dell")
elif name=="Yashwini":
    print("working in microsoft")
elif name=="Sumantha":
    print("working in Nvidia")
elif name=="Hemantha":
    print("working in wizzbox")
else:
    print("Name not mathing!!!")

# WAP to check whatever give number is odd or even

number=5

if number%2==0:
    print("number is odd")
else:
    print("number is even")