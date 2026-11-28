from datetime import datetime, date


# ==========================================
# FUNCTION 1: SET SAVINGS GOAL
# ==========================================

def set_savings_goal(user_id, target_amount, target_date):

    if target_amount <= 0:
        raise ValueError("Target amount must be greater than zero.")

    try:
        deadline = datetime.strptime(
            target_date, "%Y-%m-%d"
        ).date()
    except ValueError:
        raise ValueError("Enter date in YYYY-MM-DD format.")

    if deadline <= date.today():
        raise ValueError("Target date must be in the future.")

    savings_goal = {
        "user_id": user_id,
        "savings_goal_id": 1001,
        "target_amount": target_amount,
        "target_date": deadline,
        "amount_saved": 0,
        "goal_status": "In Progress"
    }

    return savings_goal


# ==========================================
# FUNCTION 2: UPDATE SAVINGS PROGRESS
# ==========================================

def update_savings_progress(savings_goal, contribution):

    if contribution <= 0:
        raise ValueError("Contribution must be greater than zero.")

    if savings_goal["goal_status"] == "Completed":
        raise ValueError("This savings goal is already completed.")

    savings_goal["amount_saved"] += contribution

    if savings_goal["amount_saved"] >= savings_goal["target_amount"]:
        savings_goal["amount_saved"] = savings_goal["target_amount"]
        savings_goal["goal_status"] = "Completed"

    return savings_goal


# ==========================================
# FUNCTION 3: GET SAVINGS GOAL STATUS
# ==========================================

def get_savings_goal_status(savings_goal):

    target = savings_goal["target_amount"]
    saved = savings_goal["amount_saved"]

    progress = (saved / target) * 100

    remaining = target - saved

    return {
        "amount_saved": saved,
        "target_amount": target,
        "remaining_amount": remaining,
        "progress_percentage": round(progress, 2),
        "goal_status": savings_goal["goal_status"]
    }


# ==========================================
# FUNCTION 4: SEND SAVINGS NOTIFICATION
# ==========================================

def send_savings_goal_notification(savings_goal):

    today = date.today()

    deadline = savings_goal["target_date"]

    days_remaining = (deadline - today).days

    if savings_goal["goal_status"] == "Completed":

        return "Congratulations! You have achieved your savings goal."

    elif days_remaining <= 7 and days_remaining >= 0:

        return "Reminder: Your savings deadline is approaching!"

    else:

        return "Your savings goal is progressing normally."


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    print("===================================")
    print("     SAVINGS GOAL TRACKING SYSTEM")
    print("===================================")

    user_id = input("Enter your User ID: ")

    try:

        target_amount = float(
            input("Enter your savings target: ")
        )

        target_date = input(
            "Enter your target date (YYYY-MM-DD): "
        )

        goal = set_savings_goal(
            user_id,
            target_amount,
            target_date
        )

        print("\nSavings goal successfully created!")

        while goal["goal_status"] != "Completed":

            print("\n1. Add Savings")
            print("2. View Savings Progress")
            print("3. Check Notifications")
            print("4. Exit")

            choice = input("Choose an option: ")

            if choice == "1":

                try:
                    contribution = float(
                        input("Enter contribution amount: ")
                    )

                    update_savings_progress(
                        goal, contribution
                    )

                    print("Savings updated successfully!")

                except ValueError as error:
                    print("Error:", error)

            elif choice == "2":

                status = get_savings_goal_status(goal)

                print("\n--- SAVINGS REPORT ---")
                print("Target:", status["target_amount"])
                print("Saved:", status["amount_saved"])
                print("Remaining:", status["remaining_amount"])
                print("Progress:", status["progress_percentage"], "%")
                print("Status:", status["goal_status"])

            elif choice == "3":

                notification = send_savings_goal_notification(goal)

                print("\nNOTIFICATION:", notification)

            elif choice == "4":

                print("Thank you for using the system!")
                break

            else:

                print("Invalid choice. Try again.")

        if goal["goal_status"] == "Completed":
            print("\nCongratulations! Savings goal achieved!")

    except ValueError as error:

        print("\nError:", error)


# ==========================================
# RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()