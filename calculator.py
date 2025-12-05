print("Simple calculator")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operation(+,-,/,%):")
if op =='+':
    result=num1 + num2
    print("Result is :", result)
elif op =='-':
      result=num1 - num2
      print("Result is :", result)
elif op =='*':
      result=num1 * num2
      print("Result is :", result)    
elif op =='/':
     if num2==0:
          print("it will explode")
     else:
          result=num1 / num2
          print("Result is :", result)
elif op =='%':
     result=num1%num2
     print("Reslt is :", result)
else:
     print("Enter correct input")