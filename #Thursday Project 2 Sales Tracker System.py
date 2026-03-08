#Thursday Project 2 Sales Tracker System 
#Daily Sale Tracjer(7 days)
sales=[]
print("="*40)
print("SALES TRACKER SYSTEM")
print("="*40)
#MAIN LOOP
while True:
    print("\n1. View all sales")
    print("2. Add daily sales")
    print("3. Calculate total sales")
    print("4. Calculate average sale")
    print("5. Find Best Day")
    print("6. Find Worst Day")
    print("7. Show Days Above Average")
    print("8. Exit")
    print("="*40)

    choice=input("\nChoice:")
    if choice=="8":
        print("\nThank you for using Sales Tracker!")
        break
#Data Management
#Input Validation and Error Handling
    if choice not in["1","2","3","4","5","6","7","8"]:
        print("Invade Choice!")
        continue
# Choice 1
    if choice=="1":
        count=0
        for i in range(len(sales)):
            print(f"Day {i+1}:${sales[i]:.2f}")
            count+=1
        print(f"Total entries:{count}")
    elif len(sales)==0:
        print("No sales data yet!")
# Choice 2 (Add daily sale)
    if choice=="2":
        if len(sales)>=7:
            print("Can not add more than 7 days!")
        else:
            amount=float(input("Enter sale amount:$"))
            if amount<=0:
                print("Amount must be positive!")
            else:
                sales.append(amount)
                print(f"Sales added for day {len(sales)}!")
# Choice 3(Calculate total sale)
    if choice=="3":
        total=sum(sales)
        print(f"Total sale is:${total:.2f}")
        if len(sales)<=0:
            print("No sales data yet!")
#4 Choice 4 (Average sale)
    if choice=="4":
        average= sum(sales)/len(sales)
        print(f"Average sale is:${average:.2f}")
        if len(sales)<=0:
            print("No sales data yet!")
#5 Choice 5 (Best day)
    if choice=="5":
        highest=max(sales)
        best_day=sales.index(highest)
        print(f"The best day is day {best_day+1}:${highest:.2f}")
        if len(sales)<=0:
            print("No sales data yet!")
#6 Choice 6 (Worst day)
    if choice=="6":
        lowest=min(sales)
        worst_day=sales.index(lowest)
        print(f"The worst day is day {worst_day+1}:${lowest:.2f}")
        if len(sales)<=0:
            print("No sales data yet")
#7 Choice 7 (Days above average)
    if choice=="7":
        count=0
        average2=sum(sales)/len(sales)
        print(f"Average sale is:${average2:.2f}")
        for i in range(len(sales)):
            if sales[i]>average2:
                print(f"Day {i+1}:${sales[i]:.2f}")
                count+=1
        print(f"Days above average is: {count}")

    

