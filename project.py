from datetime import datetime

employees = {
    "E101": {
        "name": "Amit",
        "leave_balance": {"Casual": 12, "Sick": 10, "Earned": 15}
    }
}

def parse_dates(d1, d2):
    try:
        start = datetime.strptime(d1, "%Y-%m-%d")
        end = datetime.strptime(d2, "%Y-%m-%d")
        if end < start:
            return None
        return start, end
    except ValueError:
        return None

def main():
    while True:
        print("\n--- Leave System ---")
        print("1. Apply Leave\n2. View Balance\n3. Exit")
        choice = input("Select option: ")

        if choice == "1":
            emp_id = input("Emp ID: ").upper()
            if emp_id not in employees:
                print("Invalid ID.")
                continue

            l_type = input("Leave Type (Casual/Sick/Earned): ").strip().capitalize()
            if l_type not in employees[emp_id]["leave_balance"]:
                print("Invalid leave type.")
                continue

            dates = parse_dates(input("From (YYYY-MM-DD): "), input("To (YYYY-MM-DD): "))
            if not dates:
                print("Invalid dates or end date before start date.")
                continue

            start, end = dates
            req_days = (end - start).days + 1
            bal = employees[emp_id]["leave_balance"][l_type]

            if req_days <= bal:
                employees[emp_id]["leave_balance"][l_type] -= req_days
                print(f"Success! Approved {req_days} days. Left: {employees[emp_id]['leave_balance'][l_type]}")
            else:
                print(f"Rejected. Requested {req_days}, but only {bal} available.")

        elif choice == "2":
            emp_id = input("Emp ID: ").upper()
            if emp_id in employees:
                emp = employees[emp_id]
                print(f"\nBalance for {emp['name']} ({emp_id}):")
                for k, v in emp["leave_balance"].items():
                    print(f"  {k}: {v}")
            else:
                print("Employee not found.")

        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Bad choice, try again.")

if __name__ == "__main__":
    main()