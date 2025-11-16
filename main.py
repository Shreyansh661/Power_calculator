cal = input("Would you like to find the square or cubes or power of a number:")
squ_num = 0
cube_num = 0
if cal.lower() == "square":
    num = int(input("Enter the range of the numbers whoes squares you would like to know: "))
    for i in range(1,num+1):
        print(i**2)

elif cal.lower() == "cube":
    num = int(input("Enter the range of the numbers whoes cubes you would like to know: "))
    for i in range(1,num+1):
        print(i**3)

elif cal.lower() == "power":
    num1 = int(input("Please enter a number: "))
    num2 = int(input("Please enter the power: "))
    print(num1**num2)

else:
    print("you have entered a wrong input")
#i'm sorry mam, i forgot your email
#can you please resend it so that i can submit my other project