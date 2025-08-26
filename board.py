import random

class board:
    def __init__(self, square_list):
        self.squares = square_list  # List of monopoly squares
        self.cur_index = 0  # Current space the player is on
        self.double_count = 0  # Number of doubles in a row

        self.chance_cards = [i for i in range(16)]  # 16 chance cards
        self.community_chest_cards = [i for i in range(16)]  # 16 community chest cards

        self.path = []  # Order of tiles visited on the board

        random.seed(10110011997114100)

    def move_to(self, space_name):  # Move to a particular space
        self.cur_index = next(i for i, square in enumerate(self.squares) if square.name == space_name)
        self.path.append(self.cur_index)

    def move(self, space):  # Move some number of spaces
        self.cur_index += space
        if self.cur_index >= len(self.squares):  # If you go over mayfair, loop back to go
            self.cur_index -= len(self.squares)
        if self.cur_index < 0:  # If you go back from go, go back to mayfair (Shouldn't ever happen)
            self.cur_index += len(self.squares) - 1

    def roll_dice(self,enable_double_rule,enable_tile_effects):

        # Roll 2 dice
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        # If doubles, add to double count else reset count
        self.double_count = self.double_count + 1 if dice1 == dice2 else 0

        # If 3 doubles in a row, go to jail and don't resolve dice
        if enable_double_rule and self.double_count == 3:
            self.go_to_jail()
            return self.cur_index

        # Add both dice together
        roll = dice1 + dice2

        # Move the player
        self.move(roll)
        self.path.append(self.cur_index)
        if enable_tile_effects:
            self.resolve_tile()  # Resolve any special effects of tile (Chance/Community Chest/Jail)

        return self.cur_index

    def resolve_tile(self):
        if self.squares[self.cur_index].name == "Go to Jail":  # Resolve Go to Jail space
            self.go_to_jail()
        elif "Chance" in self.squares[self.cur_index].name:  # Resolve Chance space
            self.draw_chance_card()
        elif "Community Chest" in self.squares[self.cur_index].name:  # Resolve Community Chest space
            self.draw_community_chest_card()

    def draw_chance_card(self):  # Trigger effect of chance card

        if len(self.chance_cards) == 0:  # Reshuffle deck if no more cards left
            self.chance_cards = [i for i in range(16)]

        card = self.chance_cards.pop(random.randint(0, len(self.chance_cards) - 1))  # Randomly select a card

        # Resolve effect - Only 0-8 have effects
        if card == 0:  # Advance to Go
            self.move_to("Go")
        elif card == 1:  # Advance to Trafalgar Square
            self.move_to("Trafalgar Square")
        elif card == 2:  # Advance to Pall Mall
            self.move_to("Pall Mall")
        elif card == 3:  # Advance to Kings Cross Station
            self.move_to("King's Cross Station")
        elif card == 4:  # Advance them to Mayfair
            self.move_to("Mayfair")
        elif card == 5:  # Go to Jail
            self.go_to_jail()
        elif card == 6:  # Go back three spaces
            self.move(-3)
            self.path.append(self.cur_index)
        elif card == 7:  # Nearest utility
            while (self.squares[self.cur_index].type != "Utility"):
                self.move(1)
            self.path.append(self.cur_index)
        elif card == 8:  # Nearest train
            while (self.squares[self.cur_index].type != "Railroad"):
                self.move(1)
            self.path.append(self.cur_index)

    def draw_community_chest_card(self):  # Trigger effect of community chest card

        if len(self.community_chest_cards) == 0:  # Reshuffle deck if no more cards left
            self.community_chest_cards = [i for i in range(16)]

        card = self.community_chest_cards.pop(
            random.randint(0, len(self.community_chest_cards) - 1))  # Randomly select a card

        if card == 0:  # Advance to Go
            self.move_to("Go")
        elif card == 1:  # Go to Jail
            self.go_to_jail()

    def go_to_jail(self):  # Sends player to jail - (This assumes you go out of jail the turn after)
        self.move_to("Jail")
