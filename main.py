import csv
import os

FILE = "tickets.csv"

def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Problem", "Status"])

def add_ticket():
    name = input("Enter employee name: ")
    problem = input("Enter problem: ")

    with open(FILE, "r") as f:
        ticket_id = sum(1 for row in csv.reader(f))

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([ticket_id, name, problem, "Open"])

    print("Ticket added successfully!")

def view_tickets():
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(" | ".join(row))

def update_ticket():
    ticket_id = input("Enter ticket ID to resolve: ")

    rows = []
    found = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

    for row in rows[1:]:
        if row[0] == ticket_id:
            row[3] = "Resolved"
            found = True

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    if found:
        print("Ticket resolved successfully!")
    else:
        print("Ticket ID not found.")

def main():
    create_file()

    while True:
        print("\n--- IT HELP DESK SYSTEM ---")
        print("1. Add Complaint")
        print("2. View Complaints")
        print("3. Resolve Complaint")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_ticket()
        elif choice == "2":
            view_tickets()
        elif choice == "3":
            update_ticket()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()