#Thursday Project 1: Business Discount Qualifier
#Name: Andrew Nguyen
#Date: 1/22/2026
print("=" * 40)
print(" DISCOUNT QUALIFICATION SYSTEM")
print("=" * 40)
print()
customer_name= input("Enter customer name:")
purchase_amount= float(input("Enter your purchase amount:$"))
loyalty_member= input("Is customer a loyalty member? (Yes/No):").lower()
year_member= int(input("How many years as a member:"))
birthday_discount= input("Is it your birthday month? (yes/no):"). lower()
first_time_discount= input("is it their first purchase? (yes/no):").lower()
age=int(input("Enter customer age:"))
Total_disccount=0
#loyalty determine tier account
if loyalty_member=="yes":
    if year_member>= 5 and purchase_amount>100:
        Total_disccount =20 
    elif year_member>=2 and year_member<= 4 and purchase_amount>100:
        Total_disccount =15
    elif year_member>=0 and year_member<=1 and purchase_amount>150:
        Total_disccount =10
#special occasions
if birthday_discount=="yes":
    Total_disccount+=5
if first_time_discount=="yes" and loyalty_member=="no":
    Total_disccount +=10 
#senior discount 
if age>=65:
    Total_disccount+=5
#Volume discount 
if loyalty_member=="no":
    if purchase_amount>500:
        Total_disccount +=25
        print(f"Volume Discount:25%")
    elif purchase_amount>300:
        Total_disccount +=15
        print(f"Volume Discount:15%")
    elif purchase_amount>150:
        Total_disccount +=10
        print(f"Volume Discount:10%")
#maximum discount
if Total_disccount>35:
    Total_disccount=35
#Calculate dollar amount
discount_amount= purchase_amount*(Total_disccount/100)
final_price= purchase_amount-discount_amount
print()
print("="*40)
print(" DISCOUNT BREAKDOWN")
print("="*40)
print()
print(f"customer:{customer_name}")
print(f"original amount:${purchase_amount:.2f}")
print(f"discount applied:")
if loyalty_member=="yes":
    if year_member>= 5 and purchase_amount>100:
        Total_disccount =20 
        print(f"Gold Member Discount:{Total_disccount}%")
    elif year_member>=2 and year_member<= 4 and purchase_amount>100:
        Total_disccount =15
        print(f"Silver Member Discount:{Total_disccount}%")
    elif year_member>=0 and year_member<=1 and purchase_amount>150:
        Total_disccount =10
        print(f"Bronze Member Discount:{Total_disccount}%")    
if birthday_discount=="yes":
    Total_disccount += 5
    print(f"Birthday bonus:5%")
if age>65:
    Total_disccount +=5
    print(f"Senior discount:5%")
print(f"Total Discount :{Total_disccount}%")
print(f"Discount Amount:${discount_amount:.2f}")
print(f"Final Price:${final_price:.2f}")

