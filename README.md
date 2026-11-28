# Savings Goal Tracking System

## 1. Project Overview

The Savings Goal Tracking System is a Python-based application designed to help users set financial savings goals, record their savings contributions, monitor their progress, and receive reminders about approaching deadlines.

The system provides a simple way for users to manage their savings objectives and track how close they are to achieving their targets.

## 2. Project Objectives

The main objectives of this project are:

- Allow users to create savings goals.
- Enable users to record savings contributions.
- Calculate the remaining amount needed to achieve a goal.
- Track savings progress using percentages.
- Notify users when their savings deadlines are approaching.
- Identify when a savings goal has been achieved.

## 3. Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

## 4. Main Features

### A. Set Savings Goal
Allows users to create a savings goal by providing a user ID, target amount, and target date.

### B. Update Savings Progress
Allows users to add contributions to their existing savings goals.

### C. View Savings Goal Status
Calculates and displays:
- Target savings amount.
- Total amount saved.
- Remaining amount.
- Progress percentage.
- Goal status.

### D. Savings Notifications
Provides reminders when the savings deadline is approaching and congratulates users when they achieve their goals.

## 5. Project Structure

```text
Savings_Goal_Tracking/
│
├── savings_goal.py
│
├── README.md
│
├── pseudocode.txt
│
└── flowchart.png
```

## 6. How to Run the Project

Follow these steps to run the application:

1. Install Python 3 on your computer.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python savings_goal.py
```

6. Follow the instructions displayed in the terminal.

## 7. Example Usage

A user can:

1. Enter their User ID.
2. Set a savings target of 50,000.
3. Enter a target date.
4. Add savings contributions.
5. View their savings progress.
6. Receive deadline reminders.

## 8. Validation

The system includes validation to ensure that:

- Savings targets are greater than zero.
- Contributions are greater than zero.
- Target dates follow the YYYY-MM-DD format.
- Target dates are in the future.
- Completed goals cannot receive additional contributions.

## 9. Expected Outcome

The expected outcome is a functional Python application that helps users organize their savings activities, monitor their financial targets, and understand their progress towards achieving their savings goals.

## 10. Author

**Name:** Alvan Kipkemboi

**Institution:** Moringa School

**Project:** Savings Goal Tracking System