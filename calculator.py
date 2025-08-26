
num1 =  input("Enter the first number: ")
num2 = input("Enter the second number: ")
operation = input("Enter operator: ")
num1 = float(num1)
num2 = float(num2)
def calc(num1, num2, operation):
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        result = num1 / num2
    else:
        result = "Invalid operation"
    return result

answer = calc(num1, num2, operation)
print("The result is: " + str(answer))