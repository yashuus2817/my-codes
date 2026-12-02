import numpy as np

# Arithmetic functions

def add(a1, a2):
    print("The sum is:\n", a1 + a2)

def sub(a1, a2):
    print("The subtraction is:\n", a1 - a2)

def mul(a1, a2):
    print("The multiplication is:\n", a1 * a2)

def div(a1, a2):
    print("The division is:\n", a1 / a2)

def fdiv(a1, a2):
    print("The floor division is:\n", a1 // a2)

def mod(a1, a2):
    print("The modulus is:\n", a1 % a2)

def exp(a1, a2):
    print("The exponent is:\n", a1 ** a2)


# Main menu

while True:

    print("\n--- ARRAY MENU ---")
    print("1. 1-D Array")
    print("2. 2-D Array")
    print("3. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:

        n = int(input("Enter size of arrays: "))

        print("Enter elements for first array:")
        a1 = np.array(list(map(float, input().split())))

        print("Enter elements for second array:")
        a2 = np.array(list(map(float, input().split())))

    elif ch == 2:

        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))

        print("Enter elements for first array:")
        a1 = np.array([list(map(float, input().split()))
                       for i in range(rows)])

        print("Enter elements for second array:")
        a2 = np.array([list(map(float, input().split()))
                       for i in range(rows)])

    elif ch == 3:
        print("Exit")
        break

    else:
        print("Invalid choice")
        continue

    # Check array dimensions

    if ch == 1 and (len(a1) != n or len(a2) != n):
        print("Invalid array size")
        continue

    if ch == 2 and (a1.shape != (rows, cols) or
                    a2.shape != (rows, cols)):
        print("Invalid array size")
        continue

    # Arithmetic menu

    while True:

        print("\n--- OPERATION MENU ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Floor Division")
        print("6. Modulus")
        print("7. Exponent")
        print("8. Back to Main Menu")

        c = int(input("Enter your choice: "))

        if c == 1:
            add(a1, a2)

        elif c == 2:
            sub(a1, a2)

        elif c == 3:
            mul(a1, a2)

        elif c == 4:
            if np.any(a2 == 0):
                print("Division by zero is not allowed")
            else:
                div(a1, a2)

        elif c == 5:
            if np.any(a2 == 0):
                print("Division by zero is not allowed")
            else:
                fdiv(a1, a2)

        elif c == 6:
            if np.any(a2 == 0):
                print("Division by zero is not allowed")
            else:
                mod(a1, a2)

        elif c == 7:
            exp(a1, a2)

        elif c == 8:
            break

        else:
            print("Invalid choice")
