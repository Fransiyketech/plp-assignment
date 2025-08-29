#Step 1: Ask the user to input his first number
num1= float(input("enter the first number:"))

#Step 2: Ask the user to input second number
num2= float(input("enter the second number:"))

#step3: Ask the user to input operation symbol
operation=input ("enter an operator(+, -, *, /, %)")

#Use if-elif-else to perform the operation
if operation== "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")


elif operation=="*":
    result= num1 * num2
    print(f"{num1}*{num2}={result}")

elif operation=="-":
    result= num1 - num2
    print(f"{num1}-{num2}={result}")

elif operation=="/":
    if num2 !=0:
       result= num1 / num2
       print(f"{num1}/{num2}={result}")
    else:
        print("Error: Zero cannot divide")

else:
    print("invalid operation")
