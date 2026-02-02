from datetime import datetime

from storage import Storage
from classes.physical_game import PhysicalGame
from classes.digital_game import DigitalGame
from classes.customer import Customer
from classes.rental import Rental


class GameStore:
    ADMIN_ID = "dji"
    ADMIN_PASS = "258"

    def __init__(self):
        self.storage = Storage("data/database.json")

        self.games = []
        self.customers = []
        self.rentals = []

        self._load_from_json()

        # If JSON has no games (first run), add 10 sample games
        if not self.games:
            self._prepopulate_catalog()
            self._save_to_json()

    # -------------------------
    # PREPOPULATE (10 games)
    # -------------------------
    def _prepopulate_catalog(self):
        sample_games = [
            ("FIFA 26", "digital", 3.0),
            ("Spider-Man", "physical", 4.0),
            ("The Last of Us", "physical", 4.5),
            ("Horizon Zero Dawn", "digital", 3.5),
            ("God of War", "physical", 5.0),
            ("Resident Evil 4", "digital", 3.0),
            ("Red Dead Redemption 2", "physical", 4.5),
            ("Cyberpunk 2077", "digital", 3.5),
            ("Elden Ring", "physical", 5.0),
            ("Assassin’s Creed Valhalla", "digital", 3.0),
        ]

        for title, game_type, rate in sample_games:
            if game_type == "physical":
                self.games.append(PhysicalGame(title, rate))
            else:
                self.games.append(DigitalGame(title, rate))

    # -------------------------
    # JSON SAVE / LOAD
    # -------------------------
    def _save_to_json(self):
        data = {"games": [], "customers": [], "rentals": []}

        for g in self.games:
            data["games"].append({
                "type": "physical" if isinstance(g, PhysicalGame) else "digital",
                "title": g.title,
                "daily_rate": g.daily_rate,
                "available": g.available
            })

        for c in self.customers:
            data["customers"].append(c.to_dict())

        for r in self.rentals:
            data["rentals"].append(r.to_dict())

        self.storage.save(data)

    def _load_from_json(self):
        data = self.storage.load()

        # Games
        self.games = []
        for g in data.get("games", []):
            if g.get("type") == "physical":
                obj = PhysicalGame(g["title"], g["daily_rate"])
            else:
                obj = DigitalGame(g["title"], g["daily_rate"])

            if g.get("available", True):
                obj.mark_returned()
            else:
                obj.mark_rented()

            self.games.append(obj)

        # Customers
        self.customers = []
        for c in data.get("customers", []):
            self.customers.append(Customer.from_dict(c))

        # Rentals
        self.rentals = []
        for r in data.get("rentals", []):
            game_obj = next((g for g in self.games if g.title == r["game_title"]), None)
            cust_obj = next((c for c in self.customers if c.customer_id == r["customer_id"]), None)
            if not game_obj or not cust_obj:
                continue

            rental = Rental(game_obj, cust_obj, r.get("days", 1))

            if "rent_date" in r:
                rental.rent_date = datetime.fromisoformat(r["rent_date"])
            if "expected_return_date" in r:
                rental.expected_return_date = datetime.fromisoformat(r["expected_return_date"])
            if r.get("actual_return_date"):
                rental.actual_return_date = datetime.fromisoformat(r["actual_return_date"])

            self.rentals.append(rental)

    # AUTH
    
    def register_customer(self, customer_id, name, password):
        if any(c.customer_id == customer_id for c in self.customers):
            return "❌ Customer ID already exists."

        self.customers.append(Customer(customer_id, name, password))
        self._save_to_json()
        return "✅ Customer registered. You can now login."

    def login_customer(self, customer_id, password):
        user = next((c for c in self.customers if c.customer_id == customer_id), None)
        if user and user.check_password(password):
            return user
        return None

    def login_admin(self, admin_id, admin_password):
        return admin_id == self.ADMIN_ID and admin_password == self.ADMIN_PASS

    def change_password(self, customer_id, old_password, new_password):
        user = next((c for c in self.customers if c.customer_id == customer_id), None)
        if not user:
            return "❌ Customer not found."
        if not user.check_password(old_password):
            return "❌ Old password is incorrect."

        user.set_password(new_password)
        self._save_to_json()
        return "✅ Password updated."

    def admin_reset_password(self, customer_id, admin_password, new_password):
        if admin_password != self.ADMIN_PASS:
            return "❌ Admin password incorrect."

        user = next((c for c in self.customers if c.customer_id == customer_id), None)
        if not user:
            return "❌ Customer not found."

        user.set_password(new_password)
        self._save_to_json()
        return "✅ Password reset by admin."

    # -------------------------
    # ADMIN: REGISTER GAME
    # -------------------------
    def register_game(self, title, daily_rate, game_type):
        if game_type == "physical":
            game = PhysicalGame(title, daily_rate)
        elif game_type == "digital":
            game = DigitalGame(title, daily_rate)
        else:
            return "❌ Invalid type. Use 'physical' or 'digital'."

        self.games.append(game)
        self._save_to_json()
        return "✅ Game registered."

    # -------------------------
    # CUSTOMER FEATURES
    # -------------------------
    def show_available_games(self):
        print("\nAvailable Games:")
        available = [g for g in self.games if g.available] #create a list of games that are currently available
        if not available:
            print("No games available.")
            return
        for g in available:
            print(f"- {g}")

    def rent_game(self, customer_id, game_title, days=1):
        customer = next((c for c in self.customers if c.customer_id == customer_id), None)
        if not customer:
            return "❌ Customer not found."

        game = next((g for g in self.games if g.title.lower() == game_title.lower() and g.available), None)
        if not game:
            return "❌ Game not available or not found." #look for a game with this title in the list  of games

        game.mark_rented()
        rental = Rental(game, customer, days)
        self.rentals.append(rental)

        self._save_to_json()

        price = game.calculate_price(days)
        return f"✅ Rented '{game.title}' for {days} day(s). Price: €{price:.2f}"

    def return_game(self, customer_id, game_title):
        rental = next(
            (r for r in self.rentals
             if r.customer.customer_id == customer_id
             and r.game.title.lower() == game_title.lower()
             and r.is_active()),
            None
        )
        if not rental:
            return "❌ No active rental found for that game."

        rental.return_game()
        self._save_to_json()
        return f"✅ Returned '{rental.game.title}'."

    def show_customer_active_rentals(self, customer_id):
        print("\nMy Active Rentals:")
        active = [r for r in self.rentals if r.customer.customer_id == customer_id and r.is_active()]
        if not active:
            print("No active rentals.")
            return
        for r in active:
            print(f"- {r}")

    def show_active_rentals(self):
        print("\nAll Active Rentals:")
        active = [r for r in self.rentals if r.is_active()]
        if not active:
            print("No active rentals.")
            return
        for r in active:
            print(f"- {r}")
