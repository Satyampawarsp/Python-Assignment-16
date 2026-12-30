def ChekNum(Num):
    if Num % 2 == 0:
        return Num,"Number is Even"
    else:
        return Num,"Number is Odd"

def main():
    Val = int(input("Enter a Number:"))
    data = ChekNum(Val)
    print(data)
if __name__ == "__main__":
    main()