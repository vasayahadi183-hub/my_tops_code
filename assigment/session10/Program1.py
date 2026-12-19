team_players = ("brawo", "sachin", "Virat Kohli", "Ishan Kishan", "jasprit", "Ravindra jadeja", "dhony", "Jasprit Bumrah", "Kuldeep ", "Axar Patel", "kapil dev")

openers = team_players[:2]
print("The Openers : ", openers)

middle = team_players[3:8]
print("The middle order : ", middle)

print("Last 3 players : ", team_players[-3:])

print("Captain First name : ", team_players[0].split()[0])
print("Captain Last name : ", team_players[0].split()[-1])