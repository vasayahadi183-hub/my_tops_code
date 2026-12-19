num = int(input("Enter a number between 1 and 8: "))

count = 1
while count <= num:
    print("*" * count)
    count += 1

while count >0:
    print("*" * count)
    count -= 1