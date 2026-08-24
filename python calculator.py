operator = input ("enter an operator: ")

num1 = float(input("enter a number 1:  "))
num2 = float(input("enter a number  2: "))

if operator == "+":
    result = num1 + num2
    print(round(result)) 
elif operator == "-":
    result = num1 - num2
    print(round(result)) 
elif operator == "*":
    result = num1 * num2
    print(round(result)) 
elif operator == "/":
   result = num1 / num2
   print(round(result)) 
else : 
    print(f"{operator} is not a valid operator")
