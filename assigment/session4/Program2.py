distance = float(input("Enter distance in km: "))
travel_class = input("SL,3A or 2A: ")
age = int(input("Enter your age: "))

sl_distance = distance * 0.80
per = sl_distance * 0.40
per1 = sl_distance * 0.50

if travel_class == "SL":
    if age <60:
        print("Fare is: ", 0)
    elif age >= 5 and age <= 12:
        print("Fare is: ", per)
    elif age > 60:
        print("Fare is: ", per1)
    else:
        print("Fare is: ", sl_distance)