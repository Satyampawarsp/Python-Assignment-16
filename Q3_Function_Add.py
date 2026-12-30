def Add(input1,input2):
    return input1+input2

def main():
    input1 = int(input("Enter a First Number:"))
    input2 = int(input("Enter a Secound Number:"))

    Sum = Add(input1,input2)
    print(Sum)

if __name__ == "__main__":
    main()