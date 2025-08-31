shop_name = input("Please enter your shop name:")
Tax = 1.1
Discount = 10
Item_price = float(input("Enter yourn price:"))
Item_Quantity = int(input("Enter number of product"))
Is_Member = input("Are you a member?")

total = Item_price * Tax * Item_Quantity
if Is_Member.lower() == "yes":
    total = total -(total*Discount/100)
else:
    total = total 
print(shop_name)
print(total)

