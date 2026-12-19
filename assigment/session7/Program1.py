total-tifins = 0
while True :    
    name = input("enter the customer name :")
    if name == "stop":
        break
    tiffin = int(input("enter the total number of tiffins:"))
    total_tiffins = total_tiffins + tiffin
    print("total tiffins :",total_tiffins)