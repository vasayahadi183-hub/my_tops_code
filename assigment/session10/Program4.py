team_players = ("virat kohli", "Rohit Sharma", "hardik pamdya", "Ishan Kishan", "Shreyas Iyyer", "Ravindra jadeja", "babar azam", "Jasprit Bumrah", "Kuldeep Yadav", "Axar Patel", "Mohammad Siraj")

reserved = ("Arshdeep Singh", "Gurnoor Brar", "K L Rahul")

team_runs = (60, 150, 70, 55, 94, 20, 11, 5, 10, 3, 5)

team_players_list = list(team_players)

team_players_list[7] = reserved[0]

team_players = tuple(team_players_list)

print("Final Scorecard : ")

total_runs = 0

for i in range(len(team_players)) :
    print(team_players[i], "-", team_runs[i])

    total_runs = total_runs + team_runs[i]

print("Total team runs : ", total_runs)