canteen_name = "navkar school canteen"
vowel = 0
space = 0

for letter in canteen_name:
    if letter in "aeiouAEIOU":
        vowel += 1
    elif letter == " ":
        space += 1
    print("vowels: ", vowel)
    print("spaces: ", space)