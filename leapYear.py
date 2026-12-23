year = int(input("Enter year: "))

# First check is it divided by 4 if yes
# divided by 100 
# divide by 400
if year % 4 ==0:
    if year % 100 == 0:
        if year % 400 ==0:
            print("leap year")  
        else:
            print("Not leap")
        
    else:
        print("leap")    
else:
    print("not leap")


