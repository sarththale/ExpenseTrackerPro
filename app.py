import sqlite3
from datetime import datetime


def get_connection():
    return sqlite3.connect("expenses.db")


# ---------------------------------
# DATE VALIDATION
# ---------------------------------

def validate_date(date_string):
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# ---------------------------------
# ADD EXPENSE
# ---------------------------------

def add_expense():

    conn = get_connection()
    cursor = conn.cursor()

    amount = float(input("Enter Amount: "))
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    paid_by = input("Paid By: ")

    while True:

        expense_date = input(
            "Date (YYYY-MM-DD): "
        )

        if validate_date(expense_date):
            break

        print("Invalid Date Format!")

    cursor.execute("""
        INSERT INTO expenses
        (amount, category, description, paid_by, expense_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        amount,
        category,
        description,
        paid_by,
        expense_date
    ))

    conn.commit()
    conn.close()

    print("\nExpense Added Successfully!")


# ---------------------------------
# VIEW EXPENSES
# ---------------------------------

def view_expenses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM expenses"
    )

    expenses = cursor.fetchall()

    print("\n===== ALL EXPENSES =====")

    if not expenses:
        print("No Expenses Found")

    else:

        print("-" * 100)

        print(
            f"{'ID':<5}"
            f"{'Amount':<12}"
            f"{'Category':<15}"
            f"{'Description':<20}"
            f"{'Paid By':<15}"
            f"{'Date':<15}"
        )

        print("-" * 100)

        for expense in expenses:

            print(
                f"{expense[0]:<5}"
                f"₹{expense[1]:<11}"
                f"{expense[2]:<15}"
                f"{expense[3]:<20}"
                f"{expense[4]:<15}"
                f"{expense[5]:<15}"
            )

    conn.close()


# ---------------------------------
# UPDATE EXPENSE
# ---------------------------------

def update_expense():

    expense_id = int(
        input("Enter Expense ID: ")
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        WHERE expense_id=?
    """, (expense_id,))

    expense = cursor.fetchone()

    if expense is None:
        print("Expense Not Found")
        conn.close()
        return

    amount = float(
        input("New Amount: ")
    )

    category = input(
        "New Category: "
    )

    description = input(
        "New Description: "
    )

    paid_by = input(
        "New Paid By: "
    )

    while True:

        expense_date = input(
            "New Date (YYYY-MM-DD): "
        )

        if validate_date(expense_date):
            break

        print("Invalid Date Format!")

    cursor.execute("""
        UPDATE expenses
        SET amount=?,
            category=?,
            description=?,
            paid_by=?,
            expense_date=?
        WHERE expense_id=?
    """, (
        amount,
        category,
        description,
        paid_by,
        expense_date,
        expense_id
    ))

    conn.commit()
    conn.close()

    print("Expense Updated Successfully!")


# ---------------------------------
# DELETE EXPENSE
# ---------------------------------

def delete_expense():

    expense_id = int(
        input("Expense ID: ")
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM expenses
        WHERE expense_id=?
    """, (expense_id,))

    conn.commit()
    conn.close()

    print("Expense Deleted Successfully!")


# ---------------------------------
# ADD CONTRIBUTION
# ---------------------------------

def add_contribution():

    expense_id = int(
        input("Expense ID: ")
    )

    contributor = input(
        "Contributor Name: "
    )

    amount = float(
        input("Contribution Amount: ")
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO contributions
        (expense_id,
        contributor_name,
        amount)
        VALUES (?, ?, ?)
    """, (
        expense_id,
        contributor,
        amount
    ))

    conn.commit()
    conn.close()

    print("Contribution Added Successfully!")


# ---------------------------------
# VIEW CONTRIBUTIONS
# ---------------------------------

def view_contributions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM contributions
    """)

    contributions = cursor.fetchall()

    print("\n===== CONTRIBUTIONS =====")

    if not contributions:
        print("No Contributions Found")

    else:

        for c in contributions:

            print(
                f"Contribution ID:{c[0]} | "
                f"Expense ID:{c[1]} | "
                f"{c[2]} | "
                f"₹{c[3]}"
            )

    conn.close()


# ---------------------------------
# MONTHLY SUMMARY
# ---------------------------------

def monthly_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
    """)

    total_expense = cursor.fetchone()[0]

    if total_expense is None:
        total_expense = 0

    cursor.execute("""
        SELECT SUM(amount)
        FROM contributions
    """)

    total_contribution = cursor.fetchone()[0]

    if total_contribution is None:
        total_contribution = 0

    actual_expense = (
        total_expense -
        total_contribution
    )

    print("\n===== SUMMARY =====")

    print(
        f"Total Expenses      : ₹{total_expense}"
    )

    print(
        f"Total Contributions : ₹{total_contribution}"
    )

    print(
        f"Actual Expense      : ₹{actual_expense}"
    )

    conn.close()


# ---------------------------------
# EXPENSE SETTLEMENT
# ---------------------------------

def expense_settlement():

    expense_id = int(
        input("Expense ID: ")
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT amount,
               description
        FROM expenses
        WHERE expense_id=?
    """, (expense_id,))

    expense = cursor.fetchone()

    if expense is None:
        print("Expense Not Found")
        return

    total_bill = expense[0]
    description = expense[1]

    cursor.execute("""
        SELECT SUM(amount)
        FROM contributions
        WHERE expense_id=?
    """, (expense_id,))

    total_contribution = cursor.fetchone()[0]

    if total_contribution is None:
        total_contribution = 0

    actual_expense = (
        total_bill -
        total_contribution
    )

    print("\n===== EXPENSE SETTLEMENT =====")

    print(
        f"Expense       : {description}"
    )

    print(
        f"Total Bill    : ₹{total_bill}"
    )

    print(
        f"Contributions : ₹{total_contribution}"
    )

    print(
        f"My Expense    : ₹{actual_expense}"
    )

    conn.close()


# ---------------------------------
# CATEGORY ANALYTICS
# ---------------------------------

def category_analytics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    results = cursor.fetchall()

    print("\n===== CATEGORY ANALYTICS =====")

    if not results:
        print("No Data Found")
        return

    highest_category = ""
    highest_amount = 0

    for category, amount in results:

        print(
            f"{category:<15} ₹{amount}"
        )

        if amount > highest_amount:

            highest_amount = amount
            highest_category = category

    print("\nTOP SPENDING CATEGORY")

    print(
        f"{highest_category} : ₹{highest_amount}"
    )

    conn.close()


# ---------------------------------
# PENDING SETTLEMENTS
# ---------------------------------

def pending_settlement():

    expense_id = int(
        input("Expense ID: ")
    )

    expected_share = float(
        input(
            "Expected Contribution Per Person: "
        )
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT contributor_name,
               amount
        FROM contributions
        WHERE expense_id=?
    """, (expense_id,))

    contributions = cursor.fetchall()

    print("\n===== PENDING SETTLEMENTS =====")

    if not contributions:
        print("No Contributions Found")
        return

    for contributor, amount in contributions:

        pending = (
            expected_share -
            amount
        )

        if pending > 0:

            print(
                f"{contributor} owes ₹{pending}"
            )

    conn.close()


# ---------------------------------
# MENU
# ---------------------------------

def menu():

    print("\n")
    print("=" * 50)
    print("         ExpenseTracker Pro")
    print("=" * 50)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Add Contribution")
    print("6. View Contributions")
    print("7. Monthly Summary")
    print("8. Expense Settlement")
    print("9. Category Analytics")
    print("10. Pending Settlements")
    print("11. Exit")


choice = 0

while choice != 11:

    menu()

    try:

        choice = int(
            input("Enter Choice: ")
        )

        if choice == 1:
            add_expense()

        elif choice == 2:
            view_expenses()

        elif choice == 3:
            update_expense()

        elif choice == 4:
            delete_expense()

        elif choice == 5:
            add_contribution()

        elif choice == 6:
            view_contributions()

        elif choice == 7:
            monthly_summary()

        elif choice == 8:
            expense_settlement()

        elif choice == 9:
            category_analytics()

        elif choice == 10:
            pending_settlement()

        elif choice == 11:
            print("Thank You For Using ExpenseTracker Pro!")

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please Enter Numbers Only!")