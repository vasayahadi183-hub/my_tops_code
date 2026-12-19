students = {"hadi" : (80, 73, 32, 68), "ahgam" : (55, 75, 50, 62), "afzal" : (40, 48, 62, 71), "mit" : (98, 75, 69, 77), "shyam" : (30, 36, 58, 68)}

def get_total(marks) :
    total = 0
    for m in marks :
        total = total + m
    return total

for name in students :
    print(name + ":", get_total(students[name]))