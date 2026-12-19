customer_name =  input("Enter your name: ")
item_name = input("Enter item name: ")
item_price = float(input("Enter item price: "))
qty = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))

print("Customer Name is {}, item name is {}and total price is {}".format(customer_name, item_name, item_price * qty))