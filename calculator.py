#variables and data types->Variables are used to store data in a program.Data types are used to define the type of data that a variable can store.
#basic calculator program
x=float(input("Enter a number:"))
y=float(input("Enter another number:"))
print("sum:",x+y)
print("subtraction:",x-y)
print("multiplication:",x*y)
print("floor division:",x/y)
print("division:",round(x/y,2))
print("modulus:",x%y)
print("exponent:",x**y)
print("average:",(x+y)/2)
print("percentage of first number over second number:",round((x/y)*100,2))
print("percentage of second number over first number:",round((y/x)*100,2))