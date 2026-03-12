def calculator():
    calc = True
    answer = float(0)
    fnumber = float(input("Enter the first number: "))
    while calc == True:
        operand = input("+\n-\n*\n/\nPick an operation: ")
        next_num = float(input("Enter the next number: "))
        if operand == "+":
            answer = add(fnumber, next_num)
        elif operand == "-":
            answer = sub(fnumber, next_num)
        elif operand == "*":
            answer = mult(fnumber, next_num)
        elif operand == "/":
            answer = div(fnumber, next_num)
        print(f"{fnumber} {operand} {next_num} = {answer}")
        cont_calc = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ")
        if cont_calc == "y":
            fnumber = answer
        else:
            calc = False
            print("\n" * 20)



def add(n1, n2):
    return n1 + n2


def sub(n1, n2):
    return n1 - n2

def mult(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2




calculator()