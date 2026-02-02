class Customer:
    def __init__(self, customer_id: str, name: str, password: str):
        self._customer_id = customer_id
        self._name = name
        self._password = password  # Lab scope: plain text (no hashing)

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @property
    def name(self) -> str:
        return self._name

    def check_password(self, password: str) -> bool:
        """Used by login."""
        return self._password == password

    def set_password(self, new_password: str) -> None:
        """Used by change/reset password flows."""
        self._password = new_password

    def to_dict(self) -> dict:
        """JSON serialization."""
        return {
            "customer_id": self._customer_id,
            "name": self._name,
            "password": self._password
        }

    @staticmethod
    def from_dict(data: dict) -> "Customer":
        """JSON deserialization."""
        return Customer(
            data["customer_id"],
            data["name"],
            data.get("password", "")
        )

    def __str__(self) -> str:
        return f"{self._customer_id} - {self._name}"
