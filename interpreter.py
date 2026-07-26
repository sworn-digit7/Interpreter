def main():
    eq = input("Expression: ").split()
    x = float(eq[0])
    y = float(eq[2])

    if eq[1] == "+":
        add(x, y)
    elif eq[1] == "-":
        minus(x, y)
    elif eq[1] == "*":
        multiply(x, y)
    else:
        divide(x, y)


def add(first, second):
    print(first + second)

def minus(first, second):
    print(first - second)

def multiply(first, second):
    print(first * second)

def divide(first, second):
    print(first / second)

main()
