
from tools.data_manager import load_data, save_data


def create_ticket(customer_id: str, description: str):
    customers = load_data("customers.json")

    customer = next(
        (c for c in customers if c["customer_id"] == customer_id),
        None
    )

    if not customer:
        return {
            "success": False,
            "message": "Customer not found."
        }

    tickets = load_data("tickets.json")

    ticket_id = f"T{len(tickets) + 1:03d}"

    ticket = {
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "description": description,
        "status": "open"
    }

    tickets.append(ticket)
    save_data("tickets.json", tickets)

    return {
        "success": True,
        "message": "Complaint registered successfully.",
        "ticket": ticket
    }


def handoff_to_human(customer_id: str, reason: str):
    customers = load_data("customers.json")

    customer = next(
        (c for c in customers if c["customer_id"] == customer_id),
        None
    )

    if not customer:
        return {
            "success": False,
            "message": "Customer not found."
        }

    print("\nHuman support requested!")
    print(f"Customer: {customer['name']}")
    print(f"Reason: {reason}")

    return {
        "success": True,
        "message": "Request forwarded to human support."
    }
