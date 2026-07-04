CheckEven=lambda no:no%2!=0
     
def main():
    Value=int(input("Enter the no:"))
    Ret=CheckEven(Value)

    if(Ret ):
        print("True")
    else:
        print("False")    

if __name__=="__main__":
    main()