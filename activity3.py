def square(s):
    result=s*s
    return result

def rectangle(l,b):
    result=l*b
    return result

def circle(r):
    pi=3.141592
    result=pi*r*r
    return result

print("Choose an option:")
print("1.Area of square:")
print("2.Area of rectangle:")
print("3.Area of circle:")
choice=input("Enter your choice:")

if choice=="1":
    s=int(input("Enter the side of the square:"))
    print(f"The are of the square is {square(s)}")
elif choice=="2":
    l=int(input("Enter the lenght of the rectangle:"))
    b=int(input("Enter the breadth of the rectangleL"))
    print(f"The area of the rectangle is {rectangle(l,b)}")
elif choice=="3":
    r=int(input("Enter the radius of the circle:"))
    print(f"The area of the circle is {circle(r)}")
else:
    print("Please choose a valid option")

