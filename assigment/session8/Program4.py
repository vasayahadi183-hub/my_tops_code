Password = input("enter your password :")

print(Password[:2]+ "*" * (len(Password)-4)+Password[-2:])