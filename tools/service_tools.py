
from tools.data_manager import load_data


def get_services(service_name: str = ""):
    services = load_data("services.json")

    if service_name:
        services = [
            service for service in services
            if service_name.lower() in service["name"].lower()
        ]

    return services


def get_available_slots(service_id: str, date: str):
    services = load_data("services.json")

    service_exists = any(
        service["service_id"] == service_id
        for service in services
    )

    if not service_exists:
        return {
            "success": False,
            "message": "Service not found."
        }

    availability = load_data("availability.json")
    appointments = load_data("appointments.json")

    available_times = availability.get(date, [])

    booked_times = [
        appointment["time"]
        for appointment in appointments
        if appointment["date"] == date
        and appointment["status"] == "booked"
    ]

    slots = [
        time for time in available_times
        if time not in booked_times
    ]

    return {
        "success": True,
        "date": date,
        "available_slots": slots
    }
