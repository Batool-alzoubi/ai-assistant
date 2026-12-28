
from tools.data_manager import load_data, save_data


def search_customer(phone: str = "", email: str = ""):
    customers = load_data("customers.json")

    for customer in customers:
        if phone and customer["phone"] == phone:
            return customer

        if email and customer["email"].lower() == email.lower():
            return customer

    return None


def create_customer(name: str, phone: str, email: str):
    customers = load_data("customers.json")

    existing = search_customer(phone=phone, email=email)

    if existing:
        return {
            "success": False,
            "message": "Customer already exists.",
            "customer": existing
        }

    customer_id = f"C{len(customers) + 1:03d}"

    customer = {
        "customer_id": customer_id,
        "name": name,
        "phone": phone,
        "email": email
    }

    customers.append(customer)
    save_data("customers.json", customers)

    return {"success": True, "customer": customer}


def update_customer(
    customer_id: str,
    name: str = "",
    phone: str = "",
    email: str = ""
):
    customers = load_data("customers.json")

    for customer in customers:
        if customer["customer_id"] == customer_id:

            if name:
                customer["name"] = name

            if phone:
                customer["phone"] = phone

            if email:
                customer["email"] = email

            save_data("customers.json", customers)

            return {"success": True, "customer": customer}

    return {"success": False, "message": "Customer not found."}
