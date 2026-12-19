team_players = ("ms dhoni", "virat kohli", "hardik pandya", "Ishan Kishan", "Shreyas Iyyer", "Ravindra jadeja", "babar azam", "Jasprit Bumrah", "Kuldeep Yadav", "Axar Patel", "Mohammad Siraj")

reserved = ("Arshdeep Singh", "Gurnoor Brar", "K L Rahul")

full_squad = team_players + reserved

print("Full Squad : ", full_squad)
print("Total Players : ", len(full_squad))

print("Player Names : ")

for names in full_squad :
    print(names)