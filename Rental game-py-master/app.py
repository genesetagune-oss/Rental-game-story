from game_store import GameStore


def run():
    store = GameStore()
    current_user = None   # Customer object when logged in
    current_role = None   # "admin" or "customer"

    while True:
        # -------------------------
        # NOT LOGGED IN
        # -------------------------
        if current_user is None and current_role is None:
            print("\n--- Game Rental System ---")
            print("1) Register (Customer)")
            print("2) Login (Customer)")
            print("3) Forgot password (Admin reset)")
            print("4) Admin login")
            print("5) Exit")

            option = input("> ").strip()

            if option == "1":
                customer_id = input("Customer ID: ").strip()
                name = input("Name: ").strip()
                password = input("Password: ").strip()
                print(store.register_customer(customer_id, name, password))

            elif option == "2":
                customer_id = input("Customer ID: ").strip()
                password = input("Password: ").strip()
                user = store.login_customer(customer_id, password)
                if user:
                    current_user = user
                    current_role = "customer"
                    print("✅ Login successful.")
                else:
                    print("❌ Invalid credentials.")

            elif option == "3":
                customer_id = input("Customer ID: ").strip()
                admin_pass = input("Admin password: ").strip()
                new_pass = input("New password: ").strip()
                print(store.admin_reset_password(customer_id, admin_pass, new_pass))

            elif option == "4":
                admin_id = input("Admin ID: ").strip()
                admin_pass = input("Admin password: ").strip()
                if store.login_admin(admin_id, admin_pass):
                    current_role = "admin"
                    print("✅ Admin login successful.")
                else:
                    print("❌ Admin login failed.")

            elif option == "5":
                print("Goodbye!")
                break

            else:
                print("❌ Invalid option.")
            continue

        # -------------------------
        # CUSTOMER MENU (LOGGED IN)
        # -------------------------
        if current_role == "customer":
            print("\n--- Customer Menu ---")
            print("1) View available games")
            print("2) Rent a game")
            print("3) Return a game")
            print("4) View my active rentals")
            print("5) Change password")
            print("6) Exit")

            option = input("> ").strip()

            if option == "1":
                store.show_available_games()

            elif option == "2":
                title = input("Game title: ").strip()
                print(store.rent_game(current_user.customer_id, title, days=1))

            elif option == "3":
                title = input("Game title: ").strip()
                print(store.return_game(current_user.customer_id, title))

            elif option == "4":
                store.show_customer_active_rentals(current_user.customer_id)

            elif option == "5":
                old_pass = input("Old password: ").strip()
                new_pass = input("New password: ").strip()
                print(store.change_password(current_user.customer_id, old_pass, new_pass))

            elif option == "6":
                current_user = None
                current_role = None
                print("✅ Logged out.")

            else:
                print("❌ Invalid option.")

        # -------------------------
        # ADMIN MENU (LOGGED IN)
        # -------------------------
        elif current_role == "admin":
            print("\n--- Admin Menu ---")
            print("1) Register game (add to catalog)")
            print("2) View available games")
            print("3) View all active rentals")
            print("4) Exit")

            option = input("> ").strip()

            if option == "1":
                game_type = input("Type (physical/digital): ").strip().lower()
                title = input("Game title: ").strip()
                
                daily_rate = float(input("Daily rate (€): ").strip())
                print(store.register_game(title, daily_rate, game_type))

            elif option == "2":
                store.show_available_games()

            elif option == "3":
                store.show_active_rentals()

            elif option == "4":
                current_role = None
                print("✅ Admin logged out.")

            else:
                print("❌ Invalid option.")
