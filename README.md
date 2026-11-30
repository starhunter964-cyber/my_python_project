# Glacier Esports Tournament Manager

## Business Problem
Glacier Esports organizes gaming tournaments and needs to track registrations, payments, costs, and entry fees. The app saves tournament records in CSV files and helps the manager estimate which entry fee to use.

## Business Question
Which team entry fee ($25, $35, or $45) produces the highest average profit for a Rocket League tournament when the number of registered teams is uncertain?

## How to Run
1. Open this project folder in VS Code.
2. If needed, install matplotlib using `python -m pip install matplotlib`.
3. Run `python main.py` from the project folder.
4. Select menu option **6** to run the entry fee simulation and save its chart.
5. Choose option **8** to save the tournament and registration CSV files before leaving.

## Menu Options
1. View tournament details
2. Update tournament details
3. Register a team
4. View teams and update payments
5. View financial summary
6. Run entry fee simulation (prints results and saves `simulation_results.png`)
7. Display charts from saved team registrations
8. Save and exit
9. Registration report

## Reports and Charts
![Entry fees collected by tournament](entry_fees_by_tournament.png)

This chart compares entry fees actually collected for each tournament, which helps identify where revenue is coming from.

![Registered and paid teams by tournament](teams_by_tournament.png)

This chart compares how many teams registered and paid, helping the manager follow up on unpaid fees.

## Simulation
**Business question:** Which entry fee—$25, $35, or $45—produces the highest average profit for a Rocket League tournament when registration numbers are uncertain?

**Owner's choice:** Set the fee charged to each registered team.

**Random input:** The number of teams registering, chosen randomly from an estimated range for each fee:

| Entry fee | Possible registered teams |
|---|---|
| $25 | 16–24 |
| $35 | 12–22 |
| $45 | 8–18 |

**How it works:** For each fee, `simulation.py` simulates 1,000 tournaments using `random.randint()`. It assumes each registered team pays the entry fee and that a tournament costs $400 plus $5 per team. Profit equals entry-fee revenue minus those costs. It compares average profit, lowest and highest profit, and the percentage of tournaments with a loss.

![Average simulated profit by entry fee](simulation_results.png)

This chart compares the average simulated profit of the three fees to help the manager choose a price.


## Files
- `main.py` – displays the menu and calls functions in the other modules
- `tournament.py` – loads and saves CSV files, manages tournaments, team registrations, payments, and finances
- `reports.py` – creates the registration report and Week 4 charts
- `simulation.py` – simulates tournament profit for three entry fees and saves the simulation chart
- `tournament.csv` – tournament details saved from the app
- `teams.csv` – registered team transactions and payments
- `entry_fees_by_tournament.png` – collected revenue by tournament
- `teams_by_tournament.png` – registered and paid teams chart
- `simulation_results.png` – average simulated tournament profit at each fee
- `README.md` – how to run, project description, and results

## Author
Hunter Price
