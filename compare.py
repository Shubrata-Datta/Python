#conditionals->conditionals are used to perform different actions based on different conditions.
#If statement->If statements are used to test a specific condition.If the condition is true, the code block within the if statement is executed.
#If-else statement->If-else statements are used to test a specific condition.If the condition is true, the code block within the if statement is executed.If the condition is false,the code block within the else statement is executed.
#If-elif-else statement->If-elif-else statements are used to test multiple conditions.If the first condition is true, the code block within the if statement is executed.If the first condition is false,the code block within the elif statement is executed.If none of the conditions are true,the code block within the else statement is executed.

x=int(input("Enter a number:"))
y=int(input("Enter another number:"))
if x<y:
    print("x is less than y")
elif x>y:
    print("x is greater than y")
else:
    print("x is equal to y")
#using or
#or->The or operator is used to combine two or more conditions.If any of the conditions are true,the code block within the if statement is executed.
if x<y or x>y:
    print("x is not equal to y")
else:
    print("x is equal to y")
#using and
#and->The and operator is used to combine two or more conditions.If all of the conditions are true,the code block within the if statement is executed.
if x<y and x>y:
    print("x is not equal to y")
else:
    print("x is equal to y")