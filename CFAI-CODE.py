from collections import deque

# =========================
# COLORS
# =========================

class Color:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'

# =========================
# KNOWLEDGE BASE (CO1)
# =========================

data = {

    "WiFi Issue": {

        "No Internet Connection": {
            "cause": "Network Failure",
            "solution": "Restart Router",
            "priority": "Medium",
            "probability": "80%"
        },

        "Slow Internet": {
            "cause": "Bandwidth Congestion",
            "solution": "Reduce Network Usage",
            "priority": "Low",
            "probability": "70%"
        },

        "Unable to Connect to WiFi": {
            "cause": "Authentication Error",
            "solution": "Reconnect WiFi",
            "priority": "Medium",
            "probability": "85%"
        }
    },

    "Password Issue": {

        "Forgot Password": {
            "cause": "User Forgot Credentials",
            "solution": "Reset Password",
            "priority": "Low",
            "probability": "95%"
        },

        "Account Locked": {
            "cause": "Multiple Failed Attempts",
            "solution": "Unlock Account",
            "priority": "Medium",
            "probability": "90%"
        }
    },

    "Software Issue": {

        "Application Crash": {
            "cause": "Application Error",
            "solution": "Restart Application",
            "priority": "High",
            "probability": "75%"
        },

        "Software Not Opening": {
            "cause": "Corrupted Files",
            "solution": "Reinstall Software",
            "priority": "High",
            "probability": "85%"
        },

        "System Freeze": {
            "cause": "Low Memory",
            "solution": "Restart System",
            "priority": "High",
            "probability": "80%"
        }
    },

    "Hardware Issue": {

        "Keyboard Not Working": {
            "cause": "Driver Failure",
            "solution": "Reinstall Keyboard Driver",
            "priority": "Medium",
            "probability": "85%"
        },

        "Mouse Not Detected": {
            "cause": "USB Connection Problem",
            "solution": "Reconnect Mouse",
            "priority": "Low",
            "probability": "90%"
        },

        "System Overheating": {
            "cause": "Cooling Fan Failure",
            "solution": "Clean or Replace Fan",
            "priority": "High",
            "probability": "80%"
        }
    },

    "Network Issue": {

        "VPN Not Connecting": {
            "cause": "VPN Configuration Error",
            "solution": "Reconfigure VPN Settings",
            "priority": "Medium",
            "probability": "85%"
        },

        "Network Cable Disconnected": {
            "cause": "Loose Cable Connection",
            "solution": "Reconnect Network Cable",
            "priority": "Low",
            "probability": "95%"
        },

        "IP Address Conflict": {
            "cause": "Duplicate IP Assignment",
            "solution": "Renew IP Address",
            "priority": "Medium",
            "probability": "80%"
        }
    }
}
# =========================
# TECHNICIAN ASSIGNMENT (CO3)
# =========================

technicians = {
    "High": "John",
    "Medium": "Bob",
    "Low": "Alice"
}

# =========================
# BFS SEARCH (CO2)
# =========================

def bfs(problem, cause, solution):

    graph = {
        problem: [cause],
        cause: [solution],
        solution: []
    }

    queue = deque([[problem]])
    visited = set()

    while queue:

        path = queue.popleft()
        node = path[-1]

        if node == solution:
            return path

        if node not in visited:

            visited.add(node)

            for neighbour in graph[node]:
                queue.append(path + [neighbour])

    return []

# =========================
# MAIN PROGRAM
# =========================

print(Color.CYAN)
print("=" * 55)
print("      AUTOMATED HELPDESK REASONER")
print("=" * 55)
print(Color.END)

# -------------------------
# CATEGORY SELECTION
# -------------------------

categories = list(data.keys())

print("\nSelect Category:\n")

for i, category in enumerate(categories, 1):
    print(f"{i}. {category}")

cat_choice = int(input("\nEnter Choice: "))

selected_category = categories[cat_choice - 1]

# -------------------------
# PROBLEM SELECTION
# -------------------------

problems = list(data[selected_category].keys())

print(f"\n{selected_category} Problems:\n")

for i, problem in enumerate(problems, 1):
    print(f"{i}. {problem}")

problem_choice = int(input("\nSelect Problem: "))

selected_problem = problems[problem_choice - 1]

# -------------------------
# DETAILS
# -------------------------

details = data[selected_category][selected_problem]

cause = details["cause"]
solution = details["solution"]
priority = details["priority"]
probability = details["probability"]

technician = technicians[priority]

# CO2 BFS PATH

path = bfs(
    selected_problem,
    cause,
    solution
)

# =========================
# MENU OPTIONS
# =========================

while True:

    print(Color.CYAN)
    print("\n" + "=" * 55)
    print("HELPDESK OPTIONS")
    print("=" * 55)
    print(Color.END)

    print("1. View Cause")
    print("2. View BFS Path & Priority")
    print("3. View Technician")
    print("4. View Probability")
    print("5. View Solution")
    print("6. View Reasoning Trace")
    print("7. View Full Report")
    print("8. Exit")

    choice = input("\nEnter Choice: ")

    # ---------------------
    # Cause
    # ---------------------

    if choice == "1":

        print(Color.GREEN)
        print("\nCause:")
        print(cause)
        print(Color.END)

    # ---------------------
    # Priority
    # ---------------------

    elif choice == "2":

       print(Color.YELLOW)
       print("\nBFS Path & Priority")
       print("-" * 40)

       print("BFS Path :", " → ".join(path))
       print("Priority :", priority)

       print(Color.END)

    # ---------------------
    # Technician
    # ---------------------

    elif choice == "3":

        print(Color.BLUE)
        print("\nAssigned Technician:")
        print(technician)
        print(Color.END)

    # ---------------------
    # Probability
    # ---------------------

    elif choice == "4":

        print(Color.GREEN)
        print("\nProbability Analysis:")
        print(probability)
        print(Color.END)

    # ---------------------
    # Solution
    # ---------------------

    elif choice == "5":

        print(Color.GREEN)
        print("\nSuggested Solution:")
        print(solution)
        print(Color.END)

    # ---------------------
    # Reasoning Trace (CO6)
    # ---------------------

    elif choice == "6":

        print(Color.BLUE)
        print("\nReasoning Trace")
        print("-" * 40)
        print(Color.END)

        print("Problem      :", selected_problem)
        print("Cause        :", cause)
        print("BFS Path     :", " → ".join(path))
        print("Priority     :", priority)
        print("Technician   :", technician)
        print("Probability  :", probability)
        print("Solution     :", solution)

    # ---------------------
    # Final Report
    # ---------------------

    elif choice == "7":

        feedback = input(
            "\nWas issue resolved? (yes/no): "
        )

        print(Color.CYAN)
        print("\n" + "=" * 55)
        print("FINAL REPORT")
        print("=" * 55)
        print(Color.END)

        print("Category     :", selected_category)
        print("Problem      :", selected_problem)
        print("Cause        :", cause)
        print("Priority     :", priority)
        print("Technician   :", technician)
        print("Probability  :", probability)
        print("Solution     :", solution)
        print("Feedback     :", feedback)

    # ---------------------
    # Exit
    # ---------------------

    elif choice == "8":

        print(Color.RED)
        print("\nThank You For Using Helpdesk Reasoner!")
        print(Color.END)
        break

    else:

        print(Color.RED)
        print("\nInvalid Choice!")
        print(Color.END)