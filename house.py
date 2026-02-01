# name=input("What's your name?")
# if name=="Alice" or name=="Bob" or name=="Charlie":
#     print("Welcome home,",name)
# elif name=="David":
#     print("Hello David, nice to see you again!")
# else:
#     print("I don't know you. Who are you?")
name=input("What's your name?")
match name:
    case "Alice":
        print("Welcome home,",name)
    case "Bob":
        print("Welcome home,",name)
    case "Charlie":
        print("Welcome home,",name)
    case "David":
        print("Hello David, nice to see you again!")
    case _:
        print("I don't know you. Who are you?")