#name="yashu"
#print(name)
#print(name.replace("yashu","yash"))
#x = 2
#x += 5
#print(x)
num1 = float(input("enter your number 1 :"))
operation = input("enter operation (+, - , / , *): ")
num2 = float(input("enter your number 2 :"))
if operation == "+":
    print(num1 + num2) 
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation =="/":
  if num2 !=0:
    print(num1/num2)
else:
    print("invalid")