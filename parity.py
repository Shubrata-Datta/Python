# x=int(input("Enter a number: "))
# if x%2==0:
#     print("Even number")
# else:
#     print("Odd number")
#doint it using function
def main():
    x=int(input("Enter a number: "))
    if is_even(x):
        print("Even number")
    else:
        print("Odd number")
def is_even(num):
    if num%2==0:
        return True
    else:
        return False
main()
#def is_even(num)
#return n%2==0 ->we can write this also

#boolean function returns true or false
#modulus operator->The modulus operator (%) is used to find the remainder of a division operation.
#If the remainder is 0 when a number is divided by 2, the number is even; otherwise, it is odd.
