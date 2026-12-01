#exception handling
#exception -> Exception is deviation from the program
#error is need to be fix that exception handling

#systax
#try:
#   //



#
# num1 = 8
# num2 = 4
# print(num1/num2)
#
# try:
#     num1=10
#     num2=0
#     print(num1/num2)
# except ZeroDivisionError as e:
#     print(e)
#     print("may number cannot be divided by zero")
#     print("since number is not divided by zero so we will divide with 1")
#     result=num1
#     print(result)

#
# name = 'Thanush'
# index = 5
# try:
#     print(name[index])
# except IndexError as e:
#     print(e)
#     print("The index value is more than string")
#     print("since the index value is more than a string so i will print last letter of the string")
#     index=name[-1]

#
# num1=8
# num2='2'
# try:
#     result=num1/num2
#     print(result)
# except Exception as e: # tuple of exceptions
#     print(e)
#     print("One of the number is zero !!!")
#     print("Correcting it")
#     result=num1
#     print(result)
# except (ZeroDivisionError,TypeError) as e: # tuple of exceptions
#     print(e)
#     # print("One of the number is zero !!!")
#     print("Correcting it")
#     result=num1
#     print(result)
#
# except TypeError as e:
#     print(e)
#     print("One of the number is in string format")
#     num2=int(num2)
#     result=num1/num2
#     print(result)
#
# else:
#     print("Executing else block")
# finally:  # Will be executed whether there is an exception or not
#     print("Finally block executed")


#custom Exceptions
#
# name='Pradyumna'
# index=6
# if index>=len(name):
#     raise Exception("Index is greater than or equal to length")
#
# else:
#     print(name[index])
#
#
# name='chinnu'
# index=5
#
# if index>len(name):
#     raise Exception("Index is greater than length")
#
# else:
#     print(name[index])