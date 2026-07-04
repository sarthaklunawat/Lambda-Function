CheckEven=lambda no:no * no*no 
     
def main():
    Value=int(input("enter the no:"))
    Ret=CheckEven(Value)
    print("Cube of the Number:",Ret)

if __name__=="__main__":
    main()