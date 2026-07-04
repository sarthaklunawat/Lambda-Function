CheckEven=lambda no1,no2,no3:no1 if (no1>no2 and no1>no3) else(no2 if no2>no3 else no3)     

def main():
    Value1 = int(input("Enter the first number: "))
    Value2 = int(input("Enter the second number: "))
    Value3 = int(input("Enter the third number: "))

    Ret =CheckEven (Value1,Value2,Value3)

    print("The Maximum number:",Ret)

if __name__=="__main__":
    main()