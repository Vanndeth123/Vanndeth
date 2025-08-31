# Build a working shopping bill calculator program - Part 1 
# Shop_name = "Beta"
# Tax = 10
# Item_price = 20
# Item_Quantity = 9 
# Member = True
# total=( Item_price + Tax * Item_price ) * Item_Quantity 

# print("Our shope name is " , Shop_name)
# print("Tax is " , Tax )
# print("Price per item is " , Item_price)
# print("Item quantity is " , Item_Quantity)
# print("Are you a member?" , Member)
# print("Total " , total)


shope_name = input("Please enter your shop name:")
Tax = 0.1
Discount = 10
Item_price = float(input("Enter yourn price:"))
Item_Quantity = int(input("Enter number of product"))
Is_Memeber = input("Are you a member")
total = Item_price * Tax * Item_Quantity
if Is_Member:
total = total -(total*Discount/10)
print(total)