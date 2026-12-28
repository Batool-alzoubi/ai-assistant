
from tools.data_manager import load_data


def send_notification(customer_id: str, message: str):
    customers = load_data("customers.json")

    customer = next(
        (c for c in customers if c["customer_id"] == customer_id),
        None
    )

    if not customer:
        return {"success": False, "message": "Customer not found."}

    print(f"\nNotification for {customer['name']}:")
    print(message)

    return {
        "success": True,
        "message": "Notification sent successfully."
    }


def send_confirmation(customer_id: str, appointment_id: str):
    appointments = load_data("appointments.json")

    appointment = next(
        (
            a for a in appointments
            if a["appointment_id"] == appointment_id
            and a["customer_id"] == customer_id
            and a["status"] == "booked"
        ),
        None
    )

    if not appointment:
        return {"success": False, "message": "Appointment not found."}

    message = (
        f"Your appointment is confirmed for "
        f"{appointment['date']} at {appointment['time']}."
    )

    return send_notification(customer_id, message)


def send_reminder(appointment_id: str):
    appointments = load_data("appointments.json")

    appointment = next(
        (
            a for a in appointments
            if a["appointment_id"] == appointment_id
            and a["status"] == "booked"
        ),
        None
    )

    if not appointment:
        return {"success": False, "message": "Appointment not found."}

    message = (
        f"Reminder: You have an appointment on "
        f"{appointment['date']} at {appointment['time']}."
    )

    return send_notification(appointment["customer_id"], message)
