customer_name = input("Enter your name: ")
item_name = input("Enter item name: ")
qty = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))

item_amout = qty * price
gst =(item_amout *5)/100
total_amount = item_amout + gst

print("total amount is {total_amount} and gst is {gst}".format(total_amount=total_amount, gst=gst))

#price [per unit : 150
#total amount is 191t(5%) : 9.1
#price per unit : 150
#enter your quntity bought : 2
#total amount is 325 gst(5%) : 15.0