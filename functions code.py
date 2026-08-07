def is_leap_year(year):
    if year % 4 == 0:
        if year % 100:
            if year % 400:
                return True
            else:
                return False
        else:
            return True
    else:
        return False


print(is_leap_year(2000))

print("-" * 40)


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def multiply(a, b):
    return a*b


def divide(a, b):
    return a/b


operations = {"+": add, "-": sub, "*": multiply, "/": divide}
cont = True
n1 = float(input("Enter your First number: "))
while cont == True:
    op = input("Enter the operation you want to carry out [+ - * /]: ")
    n2 = float(input("Enter your Second number: "))

    # if op == "+":
    #     res = add(n1, n2)
    # elif op == "-":
    #     res = sub(n1, n2)
    # elif op == "*":
    #     res = multiply(n1, n2)
    # elif op == "/":
    #     res = divide(n1, n2)
    # else:
    #     print("Please enter a Valid operation")

    res = operations[op](n1, n2)

    print(f"The result of {n1} {op} {n2} results to {res}\n")

    option = (input(
        f"Would you like to: 1. Continue the calculations with {res} or 2. Start a new calculation?(Please enter 1 or 2)"))
    if option == "1":
        n1 = res
        cont = True
    elif option == "2":
        n1 = float(input("Enter your First number"))
        cont = True
    else:
        print("Please enter a Valid input")
        cont = False
        break
