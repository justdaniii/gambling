import random

symbols = ['🍒', '🍇', '🍉', '7️⃣']

class Casino:
    def __init__(self, jetons, games, wins, losses, bet, statistic):
        self.jetons = jetons
        self.games = games
        self.wins = wins
        self.losses = losses
        self.bet = bet
        self.statistic = statistic

    def play(self):

        print(f"Welcome to Slots! \n You have {self.jetons} Jetons")
                 #if self.jetons == 0:
        while True:
            self.bet = int(input(f"How much would you like to bet? \nYour current balance is {self.jetons} jetons "))
            if self.jetons - self.bet < 0:
                print("You do not have enough Jetons to bet this amount")
                continue
            self.jetons -= self.bet
            results = random.choices(symbols, k=3)
            self.games += 1
            if results == ["7️⃣", "7️⃣", "7️⃣"]:
                print("Jackpot")
                print(' | '.join(results))
                self.jetons += self.bet * 4
                self.wins += 1
                print(f"Your new balance is {self.jetons} Jetons")
            elif results.count(results[0]) == 3:
                if results[0] == "🍒":
                    print("Triple Cherries!")
                elif results[0] == "🍇":
                    print("Triple Grapes!")
                else:
                    print("Triple Watermelon!")
                print(" | ".join(results))
                self.jetons += self.bet * 2
            else:
                print(' | '.join(results))
                self.losses += 1
                print(f"Better luck next time...")
            if self.jetons == 0:
                print("You ran out of Jetons!")
                break

            play_again = input("Would you like to play again? (y/n) ")
            if play_again == "n":
                while self.losses != 0:
                    self.statistic = (self.wins / self.losses) * 100
                    print(f"Your statistic is {self.statistic} W/L with {self.games} games played")
                break

daniel = Casino(10000, 0, 0, 0, 0, 0)
daniel.play()
