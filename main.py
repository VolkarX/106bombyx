#!/usr/bin/env python3
import math, sys

def handle_error():
    sys.stderr.write("Try: ./106bombyx -h\n")
    sys.exit(84)

def help_message():
    print("USAGE\n    ./106bombyx n [k | i0 i1]\n\nDESCRIPTION\n    n      number of first generation individuals\n    k      growth rate from 1 to 4\n    i0     initial generation (included)\n    i1     final generation (included)\n")

def check_arg(string):
    count = 0
    count2 = 0
    for char in string:
        if (char == '-'):
            handle_error()
        if (char == '.'):
            count2 = count2 + 1
    if (count + count2 > 2 or count >= 2 or count2 >= 2):
        return False
    string = string.replace("-", "")
    string = string.replace(".", "")
    if string.isnumeric():
        return True
    else:
        return False

def calcul_1(n, k):
    x = n

    for i in range(1, 101):
        print(f"{i} {x:.2f}")
        x = k * x * ((1000 - x) / 1000)

def calcul_2(n: float, i0: float, i1: float):
    for k_int in range(100, 401):
        k = k_int / 100.0
        x = n
        for i in range(1, int(i1) + 1):
            if i >= i0:
                print(f"{k:.2f} {x:.2f}")
            x = k * x * ((1000 - x) / 1000)

def main():
    args = sys.argv[1:]

    if (len(args) == 1) and (args[0] == "-h"):
        help_message()
        sys.exit(0)
    if (len(args) > 3 or len(args) < 2):
        handle_error()
    if (len(args) == 3):
        if (check_arg(args[0]) and check_arg(args[1]) and check_arg(args[2])) == False:
            handle_error()
        calcul_2(float(args[0]), float(args[1]), float(args[2]))
    if (len(args) == 2):
        if (check_arg(args[0]) and check_arg(args[1])) == False:
            handle_error()
        calcul_1(float(args[0]), float(args[1]))

if __name__ == "__main__":
    main()