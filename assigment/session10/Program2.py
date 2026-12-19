team_players = ("dhoni", "kohli", "bumrah", "jasprit", " Iyyer", "Ravindra jadeja", "kapil yadev", "gurav", "babar azam", "Axar Patel", "Mohammad Siraj")

team_runs = (60, 100, 110, 50, 74, 40, 11, 6, 7, 2, 2)

highest = team_runs[0]
for run in team_runs :
    if run > highest :
        highest = run

position = team_runs.index(highest)

print("Highest Score : ", highest)
print("Top Scorer : ", team_players[position])