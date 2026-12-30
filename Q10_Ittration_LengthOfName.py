def Name():
    count = 0
    value = input("Enter A Name:")
    for i in value:
        count += 1
    return count  

  
def main():
    Ans = Name()
    print(Ans)
if __name__ == "__main__":
    main()