#functions->Functions are reusable blocks of code that perform a specific task.
#function with parameter and argument
def hello(to="world"):
    print("hello,", to)
hello()
name = input("What is your name? ")
hello(name)
    