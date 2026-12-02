op = input("Enter your operator: ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if op == "+":
    print(num1+num2)
elif op == "-":
    print(num1-num2)
elif op =="*":
    print(num1*num2)
elif op =="/":
    print(num1/num2)
elif op =="//":
    print(num1//num2)
else:
    print("Please enter a valid operator.")                    