def inp():
    global a,b
    while True:
        try:
            a=int(input("\nEnter first number:"))
            b=int(input("Enter second number:"))
            break
        except ValueError as e:
            if e.isalpha():
                print("You have entred a string. Please enter integer.")
            elif e.isfloat():
                print("You have entred a decimal value. Please enter integer.")
            else:
                print("Please enter a number.")
    

while True:
    try:
        print("""
+------------+
| CALCULATOR |
+------------+
        """)    
        ch=int(input("\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n\nEnter you choice(or 0 to exit):"))
        if ch==1:
            inp()
            print("SUM =",a+b)
        elif ch==2:
            inp()
            print("DIFFERENCE =",a-b)
        elif ch==3:
            inp()
            print("PRODUCT =",a*b)
        elif ch==4:
            inp()
            if b==0:
                print("Can't divide by zero.")
            else:
                print("QUOTIENT=",a/b)
        elif ch==0:
            break
        else:
            print("Invalid Choice")
    except ValueError:
        print("Please enter a number.")