def sum(a,b):
    result=a+b
    return  result

def subtract(a,b):
    result=a-b
    return result

def multiply(a,b):
    result=a*b
    return result

def divide(a,b):
    result=a/b
    return result

print("Choose an option from below:")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
choice=input("Enter your choice:")

a=int(input("Enter the first number"))
b=int(input("Enter the second number"))

if choice=="1":
    print(f"The sum of the two numbers is {sum(a,b)}")
elif choice=="2":
    print(f"The difference between the two numbers is {subtract(a,b)}")
elif choice=="3":
    print(f"The product of the two numbers is {multiply(a,b)}")
elif choice=="4":
    print(f"The quotient of the two numbers is {divide(a,b)}")
else:
    print("Please choose a valid option")
    