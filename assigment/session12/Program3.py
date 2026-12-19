students = {"hadi" : (80, 73, 32, 68), "ahgam" : (55, 75, 50, 62), "afzal" : (40, 48, 62, 71), "mit" : (98, 75, 69, 77), "shyam" : (30, 36, 58, 68)}
marks = students["Rohan"]
with_grace = list(map(lambda m : min(m + 5, 100), marks))
below_40 = list(filter(lambda m : m < 40, marks))

print("Original marks : ", marks)
print("After 5 grace marks : ", with_grace)
print("Original marks below 40 : ", below_40)