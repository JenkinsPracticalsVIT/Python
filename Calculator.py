#making a calculator without oops
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
operation = input("Enter the operation to perform: ")
def calculate(num1, num2, operation):
    if operation == "+":
        return num1+num2
    elif operation == "-":
        return num1-num2
    elif operation == "*":
        return num1*num2
    elif operation == "/":
        return num1/num2
result= calculate(num1,num2,operation)


print("The result is:", result)