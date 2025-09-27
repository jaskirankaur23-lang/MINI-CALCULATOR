# calculater 
user=input("\nENTER YOUR NAME: ")
print("\n -----------------HELLO ",user.upper(),"-----------------")
print("\n********WELCOME TO MINI CALCULATOR********")
a=float(input("\n#ENTER FIRST NO. :"))
b=float(input("#ENTER SECOND NO. :"))

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def divide(a,b):
    if b==0:
        return "Error! can't divide by zero"
    return a/b

def multiply(a,b):
    return a*b

def modulas(a,b):
    return a%b

def square(a):
    return a**2

def cube(a):
    return a**3

while True:
   print("\n==> Select the operation you want to perform:")
   print("\n1. Add")
   print("2. Subtract" )
   print("3. Multiply")
   print("4. Divide")
   print("5. Modulas")
   print("6. Square")
   print("7. Cube")
   print("8. Exit")

   choice=input("\n==> select your choice to perform the operation :")    
 
   if choice=="1":
    print("**RESULT: ",add(a,b))

   elif choice=="2":
    print("**RESULT: ",subtract(a,b))

   elif choice=="3":
    print("**RESULT: " ,multiply(a,b))

   elif choice=="4":
    print("**RESULT: " ,divide(a,b))

   elif choice=="5":
    print("**RESULT: " ,modulas(a,b))
    
   elif choice=="6":
    print("**RESULT: ",square(a))   

   elif choice=="7":
    print("**RESULT: ",cube(a)) 

   elif choice=="8":
    print("--------THANK YOU--------")
    break

   else:
    print("Invalid input.Please select from 1-8.")            