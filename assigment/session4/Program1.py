distance = float(input("Enter distance in km: "))
travel_class = input("SL,3A or 2A: ")

if travel_class == "SL":
    print("Fare is: ", distance * 0.80)
elif travel_class == "3A":
    print("Fare is: ", distance * 2.10)
elif travel_class == "2A":
    print("Fare is: ", distance * 3.00)
else:
    print("Invalid travel class")