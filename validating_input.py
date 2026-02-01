# while True:
#     age = input("Enter your age: ")
#     if age.isdigit():#.isdigit() is a string method that checks if every character in the text is a numeric digit (0–9).
#         age = int(age)
#         break
#     print("Please enter a valid age.")
# print(f"Your age is {age}.")
# while True:
#     n=int(input("Enter a number: "))
#     if n>0:
#         break
# for _ in range(n):
#     print("meow")
#another way


def main():
    number=get_number()
    meow(number)
def get_number():
    while True:
        n=int(input("Enter a number: "))
        if n>0:
            break
    return n
def meow(n):
    for _ in range(n):
        print("meow")
main()