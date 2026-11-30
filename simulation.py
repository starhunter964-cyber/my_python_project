# Glacier Esports entry fee simulation for Rocket League tournaments.
# This uses the original business plan assumptions, not actual registrations.
import random
import matplotlib.pyplot as plt

TRIALS = 1000                # Number of simulated tournaments for each fee
FIXED_COST = 400            # Fixed cost to run one Rocket League tournament ($)
COST_PER_TEAM = 5           # Additional cost for each registered team ($)
MAX_TEAMS = 24              # Maximum capacity of a Rocket League tournament

# Each entry fee has an estimated minimum and maximum number of teams.
ENTRY_FEES = [25, 35, 45]
MIN_TEAMS = [16, 12, 8]
MAX_DEMAND = [24, 22, 18]


def simulate_tournament(entry_fee, minimum, maximum):
    # Simulate one tournament and return its profit.
    registered = random.randint(minimum, maximum)
    if registered > MAX_TEAMS:
        registered = MAX_TEAMS
    revenue = entry_fee * registered
    expenses = FIXED_COST + COST_PER_TEAM * registered
    profit = revenue - expenses
    return profit


def run_simulation():
    # Compare 1,000 randomly simulated tournaments for each entry fee.
    averages = []
    minimum_profits = []
    maximum_profits = []
    loss_rates = []

    print("\n--- Glacier Esports Entry Fee Simulation ---")
    print("Each fee is tested across", TRIALS, "Rocket League tournaments.")
    print("Fee    Average Profit    Lowest    Highest    Losing Events")

    for i in range(len(ENTRY_FEES)):
        total_profit = 0
        losing_tournaments = 0
        lowest = 0
        highest = 0

        for trial in range(TRIALS):
            profit = simulate_tournament(ENTRY_FEES[i], MIN_TEAMS[i], MAX_DEMAND[i])
            total_profit = total_profit + profit
            if trial == 0:
                lowest = profit
                highest = profit
            if profit < lowest:
                lowest = profit
            if profit > highest:
                highest = profit
            if profit < 0:
                losing_tournaments = losing_tournaments + 1

        average = total_profit / TRIALS
        loss_rate = losing_tournaments / TRIALS * 100
        averages.append(average)
        minimum_profits.append(lowest)
        maximum_profits.append(highest)
        loss_rates.append(loss_rate)

        print("$" + str(ENTRY_FEES[i]), "   $" + format(average, ".2f"),
              "         $" + str(lowest), "   $" + str(highest),
              "     " + format(loss_rate, ".1f") + "%")

    # Recommend the entry fee with the highest average profit.
    best = 0
    if averages[1] > averages[best]:
        best = 1
    if averages[2] > averages[best]:
        best = 2

    print("\nRecommendation: charge $" + str(ENTRY_FEES[best]) + " per team.")
    print("Estimated average profit: $" + format(averages[best], ".2f"))
    print("Estimated chance of a losing tournament:", format(loss_rates[best], ".1f") + "%")
    print("The recommendation is based on average profit, not the lowest risk.")

    # Create a bar chart comparing average profit for all three fees.
    fee_labels = []
    for fee in ENTRY_FEES:
        fee_labels.append("$" + str(fee))
    plt.figure()
    plt.bar(fee_labels, averages)
    plt.title("Rocket League: Average Profit by Entry Fee")
    plt.xlabel("Entry Fee per Team ($)")
    plt.ylabel("Average Tournament Profit ($)")
    plt.tight_layout()
    plt.savefig("simulation_results.png")
    plt.close()
    print("Saved simulation_results.png")
