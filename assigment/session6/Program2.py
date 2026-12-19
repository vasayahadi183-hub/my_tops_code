volunteer_code = "FEST26"
attemps = 0
unlocked = False
while attemps < 3 and unlocked == False:
    volunteer_code_input = input("Enter volunteer code: ")
    attemps += 1
    if volunteer_code_input == "FEST26":
        unlocked = True
if unlocked== True:
    print("Access granted")
else:
    print("Access denied")