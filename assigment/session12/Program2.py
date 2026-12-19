students = {"hadi" : (80, 73, 32, 68), "ahgam" : (55, 75, 50, 62), "afzal" : (40, 48, 62, 71), "mit" : (98, 75, 69, 77), "shyam" : (30, 36, 58, 68)}

def get_total(marks) :
    total = 0
    for m in marks :
        total = total + m
    return total

def get_grade(percentage) :
    if percentage >= 75 :
        return "A"
    elif percentage >= 60 :
        return "B"
    elif percentage >= 40 :
        return "C"
    else :
        return "F"

def get_result(marks) :
    total = get_total(marks)
    percentage = total / 400 * 100
    grade = get_grade(percentage)
    return total, percentage, grade

for name in students :
    total, percentage, grade = get_result(students[name])
    print(name, "Total : ", total, "Percentage : ", str(percentage) + "%", "Grade : ", grade)