
from tools.data_manager import load_data, save_data
from tools.service_tools import get_available_slots


def search_customer_appointments(customer_id: str):
    appointments = load_data("appointments.json")

    customer_appointments = [
        appointment for appointment in appointments
        if appointment["customer_id"] == customer_id
        and appointment["status"] == "booked"
    ]

    return {
        "success": True,
        "appointments": customer_appointments
    }


def book_appointment(customer_id, service_id, date, time):
    customers = load_data("customers.json")

    if not any(c["customer_id"] == customer_id for c in customers):
        return {"success": False, "message": "Customer not found."}

    availability = get_available_slots(service_id, date)

    if not availability["success"]:
        return availability

    if time not in availability["available_slots"]:
        return {
            "success": False,
            "message": "This time slot is not available."
        }

    appointments = load_data("appointments.json")

    appointment_id = f"A{len(appointments) + 1:03d}"

    appointment = {
        "appointment_id": appointment_id,
        "customer_id": customer_id,
        "service_id": service_id,
        "date": date,
        "time": time,
        "status": "booked"
    }

    appointments.append(appointment)
    save_data("appointments.json", appointments)

    return {
        "success": True,
        "message": "Appointment booked successfully.",
        "appointment": appointment
    }


def reschedule_appointment(appointment_id, new_date, new_time):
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
        return {
            "success": False,
            "message": "Appointment not found."
        }

    availability = get_available_slots(
        appointment["service_id"],
        new_date
    )

    if not availability["success"]:
        return availability

    if new_time not in availability["available_slots"]:
        return {
            "success": False,
            "message": "This time slot is not available."
        }

    appointment["date"] = new_date
    appointment["time"] = new_time

    save_data("appointments.json", appointments)

    return {
        "success": True,
        "message": "Appointment rescheduled successfully.",
        "appointment": appointment
    }


def cancel_appointment(appointment_id, confirmed):
    if confirmed is not True:
        return {
            "success": False,
            "message": "Customer confirmation is required."
        }

    appointments = load_data("appointments.json")

    for appointment in appointments:
        if (
            appointment["appointment_id"] == appointment_id
            and appointment["status"] == "booked"
        ):
            appointment["status"] = "cancelled"
            save_data("appointments.json", appointments)

            return {
                "success": True,
                "message": "Appointment cancelled successfully.",
                "appointment": appointment
            }

    return {
        "success": False,
        "message": "Appointment not found."
    }
