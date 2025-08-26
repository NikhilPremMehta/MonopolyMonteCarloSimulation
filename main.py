from board_square import board_square
from board import board
import matplotlib.pyplot as plt
from collections import Counter


board_squares_uk =[
#Creates the board tiles
	board_square("Go", "darkgrey", "None"),
	board_square("Old Kent Road", "brown", "None"),
	board_square("Community Chest 1", "darkgrey", "None"),
	board_square("Whitechapel Road", "brown", "None"),
	board_square("Income Tax", "darkgrey", "None"),
	board_square("King's Cross Station", "black", "Railroad"),
	board_square("The Angel, Islington", "deepskyblue", "None"),
	board_square("Chance 1", "darkgrey", "None"),
	board_square("Euston Road", "deepskyblue", "None"),
	board_square("Pentonville Road", "deepskyblue", "None"),
	board_square("Jail", "darkgrey", "None"),
	board_square("Pall Mall", "deeppink", "None"),
	board_square("Electric Company", "darkgrey", "Utility"),
	board_square("Whitehall", "deeppink", "None"),
	board_square("Northumberland Avenue", "deeppink", "None"),
	board_square("Marylebone Station", "black", "Railroad"),
	board_square("Bow Street", "orange", "None"),
	board_square("Community Chest 2", "darkgrey", "None"),
	board_square("Marlborough Street", "orange", "None"),
	board_square("Vine Street", "orange", "None"),
	board_square("Free Parking", "darkgrey", "None"),
	board_square("Strand", "red", "None"),
	board_square("Chance 2", "darkgrey", "None"),
	board_square("Fleet Street", "red", "None"),
	board_square("Trafalgar Square", "red", "None"),
	board_square("Fenchurch St. Station", "Black", "Railroad"),
	board_square("Leicester Square", "yellow", "None"),
	board_square("Coventry Street", "yellow", "None"),
	board_square("Water Works", "darkgrey", "Utility"),
	board_square("Piccadilly", "yellow", "None"),
	board_square("Go to Jail", "darkgrey", "None"),
	board_square("Regent Street", "green", "None"),
	board_square("Oxford Street", "green", "None"),
	board_square("Community Chest 3", "darkgrey", "None"),
	board_square("Bond Street", "green", "None"),
	board_square("Liverpool St. Station", "black", "Railroad"),
	board_square("Chance 3", "darkgrey", "None"),
	board_square("Park Lane", "darkblue", "None"),
	board_square("Super Tax", "darkgrey", "None"),
	board_square("Mayfair", "darkblue", "None")
]

game_board = board(board_squares_uk)
num_trials = 100000

for i in range(num_trials):
#Roll the dice num_trials number of times
	game_board.roll_dice(True, True)
	count = Counter(game_board.path) #Very inefficient - why do i store the whole path? Just store the counter in the gameboard
#Turns the list into a frequency dictionary

#Creates the coloring for the bar graph
colors = []
for i in range(len(game_board.squares)):
	colors.append(game_board.squares[i].color)


#Creates the bar graph
plt.bar(x =[i for i in range(len(game_board.squares))], height =[100 * i / len(game_board.path) for i in dict(sorted(count.items())).values()], color = colors)

plt.title("Probability Distribution of Monopoly Squares")
plt.xlabel("Tile Index")
plt.ylabel("Percent Landed On (%)")

plt.show()
