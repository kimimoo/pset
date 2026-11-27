expression=input()
operator=["+","-","*","/"]
for i in expression:
    if i in operator:
        operation=i
        num1,num2=expression.split(operation)
        break
if operation=="+":
    print(float(num1)+float(num2))

elif operation=="-":
    print(float(num1)-float(num2))

elif operation=="/":
    print(float(num1)/float(num2))

elif operation=="*":
    print(float(num1)*float(num2))