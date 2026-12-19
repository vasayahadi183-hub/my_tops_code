distance = float(input("Enter distance in km: "))
travel_class = input("SL,3A or 2A: ")
age = int(input("Enter your age: "))

if(distance <=0 or distance>=3000):
    print("Invalid input")
elif (age < 1 or age>=120):
    print(" input valid age")