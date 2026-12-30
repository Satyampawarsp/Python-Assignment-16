def CheckNumber():
    value = int(input("Enter a Number:"))

    if value > 0 and value != 0:
        return "Positive Number"
    elif value < 0 and value != 0:
        return "Negative Number"
    elif value == 0:
        return "Zero"
    else:
        return "This is not an int value please check"
def main():
    Ans = CheckNumber()
    print(Ans)

if __name__ == '__main__':
    main()