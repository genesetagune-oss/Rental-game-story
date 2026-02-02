from classes.game import Game


class PhysicalGame(Game):
    # Polymorphism: same method different behavior
    def calculate_price(self, days: int) -> float:
        handling_fee = 2.0  # extra cost for physical game
        return (self.daily_rate * days) + handling_fee

    def __str__(self) -> str:
        status = "Available" if self.available else "Rented"
        return f"{self.title} (Physical) - {status}"