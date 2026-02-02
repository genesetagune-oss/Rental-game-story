from datetime import datetime, timedelta

class Rental:
    def __init__(self, game, customer, days: int = 1):
        # Encapsulation: rental stores objects 
        self.game = game
        self.customer = customer
        self.days = days

        self.rent_date = datetime.now()
        self.expected_return_date = self.rent_date + timedelta(days=days)
        self.actual_return_date = None

    def return_game(self) -> None:
        """Marks rental as returned and makes the game available again."""
        self.actual_return_date = datetime.now()
        self.game.mark_returned()

    def is_active(self) -> bool:
        """True if the rental has not been returned yet."""
        return self.actual_return_date is None

    def to_dict(self) -> dict:
        """Convert Rental -> dict (for JSON)."""
        return {
            "game_title": self.game.title,
            "customer_id": self.customer.customer_id,
            "days": self.days,
            "rent_date": self.rent_date.isoformat(),
            "expected_return_date": self.expected_return_date.isoformat(),
            "actual_return_date": (
                None if self.actual_return_date is None else self.actual_return_date.isoformat()
            ),
        }

    def __str__(self) -> str:
        status = "Active" if self.is_active() else "Returned"
        return f"{self.customer.name} rented '{self.game.title}' ({status})"
