# Sports Scoreboard
# Python 3 standard library only


# PART 1: Create the parent Sport class
class Sport:

    def __init__(self, player_name, player_score):
        self.player = player_name
        self.__score = 0

        # Set the starting score using the setter
        self.set_score(player_score)

    # Getter method to access the private score
    def get_score(self):
        return self.__score

    # Setter method to update and validate the score
    def set_score(self, updated_score):

        valid_score = type(updated_score) is int and updated_score >= 0

        if valid_score:
            self.__score = updated_score
        else:
            print(f"Invalid score {updated_score!r}: Enter a whole number greater than or equal to 0.")

        return valid_score

    # Common methods of the parent class
    def info(self):
        print(f"Player: {self.player} | Score: {self.get_score()} points")

    def play(self):
        print(f"{self.player} is playing.")


# PART 2: Create the Baseball child class
class Baseball(Sport):

    # Override the parent's info() method
    def info(self):
        print(f"Baseball Player - {self.player}: {self.get_score()} runs")

    def play(self):
        print(f"{self.player} hits the ball for a home run!")


# PART 3: Create the Football child class
class Football(Sport):

    def info(self):
        print(f"Football Player - {self.player}: {self.get_score()} goals")

    # Override the parent's play() method
    def play(self):
        print(f"{self.player} kicks the ball and scores a goal!")


# PART 4: Create another child class
class Basketball(Sport):

    def play(self):
        print(f"{self.player} scores with a three-pointer!")


# PART 5: Create player objects
player_name = input("Enter the baseball player's name: ")
player_runs = int(input("Enter the number of baseball runs: "))

players = [
    Baseball(player_name, player_runs),
    Football("Marco", 2),
    Basketball("Nina", 12)
]


# PART 6: Display the scoreboard
for player_info in players:
    player_info.info()
    player_info.play()


# PART 7: Test encapsulation
baseball_player = players[0]
football_player = players[1]

baseball_player.__score = 999

print("Score after changing __score directly:", baseball_player.get_score())

print("Stored object attributes:", sorted(vars(baseball_player)))


# PART 8: Test score validation
for new_value in [100, -5, "abc"]:
    baseball_player.set_score(new_value)

print("Final baseball runs:", baseball_player.get_score())
print("Final football goals:", football_player.get_score())


# Check an invalid starting score
Sport("Nobody", -3).info()