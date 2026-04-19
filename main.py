num = int(input("Enter a number: "))
if num>=50:
    print("The number is greater than or equal to 50.")
    if num%2==0:
        print("It is an even number too.")
    else:
        print("It is an odd number too.")
else:
    print("The number is less than 50.")