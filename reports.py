# Registration reports and charts for Glacier Esports.
import matplotlib.pyplot as plt
import tournament



def registration_report():
    print("\n--- Glacier Esports Registration Report ---")
    if len(tournament.teams) == 0:
        print("No team registrations have been recorded yet.")
        return

    total_teams = len(tournament.teams)
    paid_teams = 0
    collected = 0.0
    total_players = 0
    most_teams = 0
    top_tournament = "None"

    for team in tournament.teams:
        total_players = total_players + team["players"]
        if team["paid"] == "Yes":
            paid_teams = paid_teams + 1
            collected = collected + tournament.tournaments[team["tournament_id"]]["entry_fee"]

    print("Teams registered:", total_teams)
    print("Teams paid:", paid_teams)
    print("Total players:", total_players)
    print("Collected entry fees: $" + format(collected, ".2f"))
    print("Average players per team:", format(total_players / total_teams, ".2f"))
    print("Payment rate:", format(paid_teams / total_teams * 100, ".1f") + "%")
    print("\nRegistrations by tournament:")

    for tournament_id in tournament.tournaments:
        count = 0
        paid_count = 0
        amount = 0.0
        for team in tournament.teams:
            if team["tournament_id"] == tournament_id:
                count = count + 1
                if team["paid"] == "Yes":
                    paid_count = paid_count + 1
                    amount = amount + tournament.tournaments[tournament_id]["entry_fee"]
        print(tournament_id, "-", tournament.tournaments[tournament_id]["game"],
              "| Registered:", count, "| Paid:", paid_count,
              "| Collected: $" + format(amount, ".2f"))
        if count > most_teams:
            most_teams = count
            top_tournament = tournament_id

    print("Top tournament by registrations:", top_tournament,
          "(" + str(most_teams) + " teams)")


def create_charts():
    if len(tournament.teams) == 0:
        print("No registrations yet. Add a team before creating charts.")
        return

    names = []
    registered = []
    paid_counts = []
    collected = []

    for tournament_id in tournament.tournaments:
        names.append(tournament_id)
        count = 0
        paid = 0
        amount = 0.0
        for team in tournament.teams:
            if team["tournament_id"] == tournament_id:
                count = count + 1
                if team["paid"] == "Yes":
                    paid = paid + 1
                    amount = amount + tournament.tournaments[tournament_id]["entry_fee"]
        registered.append(count)
        paid_counts.append(paid)
        collected.append(amount)

    plt.bar(names, collected)
    plt.title("Entry Fees Collected by Tournament")
    plt.xlabel("Tournament ID")
    plt.ylabel("Entry Fees Collected ($)")
    plt.tight_layout()
    plt.savefig("entry_fees_by_tournament.png")
    plt.close()

    plt.plot(names, registered, marker="o", label="Registered teams")
    plt.plot(names, paid_counts, marker="o", label="Paid teams")
    plt.title("Registered and Paid Teams by Tournament")
    plt.xlabel("Tournament ID")
    plt.ylabel("Number of Teams")
    plt.legend()
    plt.tight_layout()
    plt.savefig("teams_by_tournament.png")
    plt.close()

    print("Saved entry_fees_by_tournament.png")
    print("Saved teams_by_tournament.png")
