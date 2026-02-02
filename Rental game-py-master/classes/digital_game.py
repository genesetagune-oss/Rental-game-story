from classes.game import Game


class DigitalGame(Game):
    def calculate_price(self, days: int) -> float:
        discount = 0.10 # discount 10 %
        return (self.daily_rate * days) * (1 - discount)

    def __str__(self) -> str:
        status = "Available" if self.available else "Rented"
        return f"{self.title} (Digital) - {status}"
