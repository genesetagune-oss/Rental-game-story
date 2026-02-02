from abc import ABC, abstractmethod


class Game(ABC):
    def __init__(self, title: str, daily_rate: float):
        # Encapsulation
        self._title = title
        self._daily_rate = daily_rate
        self._available = True  # starts available

    # Read-only access (Encapsulation)
    @property
    def title(self) -> str:
        return self._title

    @property
    def daily_rate(self) -> float:
        return self._daily_rate

    @property
    def available(self) -> bool:
        return self._available

    # Controlled changes (Encapsulation)
    def mark_rented(self) -> None:
        self._available = False

    def mark_returned(self) -> None:
        self._available = True

    @abstractmethod
    def calculate_price(self, days: int) -> float:
        raise NotImplementedError

    def __str__(self) -> str:
        status = "Available" if self._available else "Rented"
        return f"{self._title} - {status}"

