dish = ["veg paratha", "chole bhature", "pav bhaji", "idli sambhar", "dosa", "vada pav"]
price = [50, 80, 100, 60, 70, 40]
total = 0
costly_count = 0
for i in price:
    total = total + i
    if i > 60:
        costly_count==costly_count + 1
print("Total: ", total)
print("Number of items with price greater than 60: ", costly_count) 