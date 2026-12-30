def DivisibleBy(value):
    if value % 5 == 0 :
        return True
    else:
        return False

def main():
    value = int(input("Enter a Number:"))
    Ans = DivisibleBy(value=value)
    print(Ans)
if __name__ == "__main__":
    main()