
tickets = [
    {"id": 101, "title": "AWS EC2 Instance Issue", "priority": "High", "status": "Open"},
    {"id": 102, "title": "VPN Connection Issue", "priority": "Medium", "status": "Closed"},
    {"id": 103, "title": "GitHub Actions Pipeline Failure", "priority": "High", "status": "Open"}
]

status_options = ("Open", "Closed")


def view_tickets():

    print("\n ALL TICKETS ")

    for i in range(len(tickets)):
        print("\nID:", tickets[i]["id"])
        print("Title:", tickets[i]["title"])
        print("Priority:", tickets[i]["priority"])
        print("Status:", tickets[i]["status"])


def add_ticket():

    title = input("Enter Ticket Title: ")
    priority = input("Enter Priority: ")

    ticket_id = 100 + len(tickets) + 1

    new_ticket = {
        "id": ticket_id,
        "title": title,
        "priority": priority,
        "status": "Open"
    }

    tickets.append(new_ticket)

    print("Ticket Added Successfully!")


def search_ticket():

    search_id = int(input("Enter Ticket ID: "))

    for i in range(len(tickets)):
        if tickets[i]["id"] == search_id:
            print(tickets[i])
            return

    print("Ticket Not Found!")


def update_ticket():

    update_id = int(input("Enter Ticket ID: "))

    for i in range(len(tickets)):
        if tickets[i]["id"] == update_id:

            new_status = input("Enter New Status (Open/Closed): ")

            if new_status in status_options:
                tickets[i]["status"] = new_status
                print("Status Updated Successfully!")
            else:
                print("Invalid Status!")

            return

    print("Ticket Not Found!")


def ticket_summary():

    open_count = 0
    closed_count = 0
    high_count = 0

    priorities = set()

    for i in range(len(tickets)):

        if tickets[i]["status"] == "Open":
            open_count += 1

        elif tickets[i]["status"] == "Closed":
            closed_count += 1

        if tickets[i]["priority"] == "High":
            high_count += 1

        priorities.add(tickets[i]["priority"])

    print("\n===== TICKET SUMMARY =====")
    print("Total Tickets:", len(tickets))
    print("Open Tickets:", open_count)
    print("Closed Tickets:", closed_count)
    print("High Priority Tickets:", high_count)
    print("Unique Priorities:", priorities)


while True:

    print("\n IT SUPPORT TICKET SYSTEM ")
    print("1. View All Tickets")
    print("2. Add New Ticket")
    print("3. Search Ticket")
    print("4. Update Ticket Status")
    print("5. Ticket Summary")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            view_tickets()

        case 2:
            add_ticket()

        case 3:
            search_ticket()

        case 4:
            update_ticket()

        case 5:
            ticket_summary()

        
            break

        case _:
            print("Invalid Choice!")
