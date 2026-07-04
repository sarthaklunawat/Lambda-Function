CheckEven=lambda no1,no2:(no1 if no1>no2  else no2 )
     
def main():
    Value1=int(input("Enter the no1:"))
    Value2=int(input("Enter the no2:"))
    Ret=CheckEven(Value1,Value2)
    
    
    print("The Maximum number:",Ret)

if __name__=="__main__":
    main()