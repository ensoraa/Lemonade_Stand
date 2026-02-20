
import random


class LemonadeStand:

    def gamestart(self):
        self.daycycle = 0
        self.money = 5
        print("Welcome to my Lemonade Stand Game :D")
        self.name = str(input("Whats your name?\n"))

    def daycount(self):
        self.daycycle += 1
        print(f"\n Day {self.daycycle}\n")

    def make_lemonade(self):
        self.amount = 0
        self.cost = 0
        print(self.money)
        self.amount = float(input("How much Lemonade would you like to make today? One Lemonade costs 0.20$ to make\n"))
        while self.amount*0.2 > self.money:
            print("you are too broke for that")
            self.amount = float(input("choose again\n"))
        self.cost = float(input("And how much would you like to sell your Lemonade for?\n"))
        self.money = self.money-(self.amount*0.2)

    def success_rate(self):
        if self.cost > 5:
            self.success = random.uniform(0, 1)
        elif self.cost > 2:
            self.success = random.uniform(0, 0.4)
        elif self.cost > 1.5:
            self.success = random.uniform(0.4, 0.7)
        elif self.cost > 1:
            self.success = random.uniform(0.8, 1)

    def sell_lemonade(self):
        self.sold = round(self.amount*self.success)
        self.earnings = self.sold*self.cost
        self.money = self.money+self.earnings
        print(f"You managed to sell {self.sold}. The Rest of the Lemonade you made for today spoiled :(")
        print(f"in total you earned a whole {self.earnings:10.2f}!!")
        print(f"your money now totals {self.money:10.2f}")

    @staticmethod
    def gameloop():
        game = LemonadeStand()
        game.gamestart()
        while True:
            game.daycount()
            game.make_lemonade()
            game.success_rate()
            game.sell_lemonade()


if __name__ == "__main__":

    LemonadeStand.gameloop()
