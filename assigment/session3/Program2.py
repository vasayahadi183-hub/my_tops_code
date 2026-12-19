customer_name = input ("Enter your name: ")
item_name = input ("Enter item name: ")
qty = int(input ("Enter quantity: "))
price = float(input ("Enter price per unit: "))

item_amout = qty * price
gst = item_amout * 0.18
total_amount = item_amout + gst

print("total amount is{total_amount} and gst is {gst}".format(total_amount=total_amount, gst=gst))