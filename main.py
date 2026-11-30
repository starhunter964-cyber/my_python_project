# Glacier Esports Tournament Manager - Week 4
# Run this file to open the app.
import tournament
import reports


def show_menu():
    print("\n=== Glacier Esports Tournament Manager ===")
    print("1. View tournament details")
    print("2. Update tournament details")
    print("3. Register a team")
    print("4. View teams and update payments")
    print("5. View financial summary")
    print("6. Run entry fee simulation (later week)")
    print("7. Display charts")
    print("8. Save and exit")
    print("9. Registration report")


def main():
    tournament.load_data()
    while True:
        show_menu()
        choice = input("Choose an option (1-9): ").strip()
        if choice == "1":
            tournament.view_tournaments()
        elif choice == "2":
            tournament.update_tournament()
        elif choice == "3":
            tournament.register_team()
        elif choice == "4":
            tournament.view_teams_and_payments()
        elif choice == "5":
            tournament.financial_summary()
        elif choice == "6":
            print("Entry fee simulation will be added in a later week.")
        elif choice == "7":
            reports.create_charts()
        elif choice == "8":
            tournament.save_data()
            print("Tournament details and registrations saved. Goodbye!")
            break
        elif choice == "9":
            reports.registration_report()
        else:
            print("Invalid menu option. Please choose 1 through 9.")


main()
