from player_reader import PlayerReader
from statistics import Statistics
from matchers import All, And, Not, HasAtLeast, PlaysIn, Or

url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(url))

matcher = And(
    Not(HasAtLeast(2, "goals")),
    PlaysIn("NYR")
)


filtered_with_all = stats.matches(All())
print(len(filtered_with_all))

filtered_nyr = stats.matches(matcher)
for player in filtered_nyr:
    print(player)

print(" ")

matcher = Or(
    HasAtLeast(45, "goals"),
    HasAtLeast(70, "assists")
)

for player in stats.matches(matcher):
    print(player)


print(" ")
matcher = And(
    HasAtLeast(70, "points"),
    Or(
        PlaysIn("COL"),
        PlaysIn("FLA"),
        PlaysIn("BOS")
    )
)

for player in stats.matches(matcher):
    print(player)