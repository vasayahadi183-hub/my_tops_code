fee = 1500
rate = 4.5
name = "vault"
flag = True
workouts = ["yoga", "cardio", "strength training"]

traineer = {"name": "John Doe", "age": 30, "experience": 5}

print("Fee type: ", type(fee))
print("Rate type: ", type(rate))
print("Name type: ", type(name))
print("Flag type: ", type(flag))
print("Workouts type: ", type(workouts))
print("Traineer type: ", type(traineer))

fee_copy = fee
print("ID of fee: ", id(fee))
print("ID of fee_copy: ", id(fee_copy))

fee_copy = 2000
print("ID of fee after change: ", id(fee))
print("ID of fee_copy after change: ", id(fee_copy))