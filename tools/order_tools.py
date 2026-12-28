
from tools.data_manager import load_data, save_data


def verify_customer(phone="", email=""):
    if not phone and not email:
        return None

    customers = load_data("customers.json")

    for customer in customers:
        phone_matches = (
            not phone or customer["phone"] == phone
        )

        email_matches = (
            not email or customer["email"].lower() == email.lower()
        )

        if phone_matches and email_matches:
            return customer

    return None


def search_orders(order_id: str = "", phone: str = "", email: str = ""):
    customer = verify_customer(phone, email)

    if not customer:
        return {
            "success": False,
            "message": "Please provide valid registered phone or email."
        }

    orders = load_data("orders.json")

    customer_orders = [
        order for order in orders
        if order["customer_id"] == customer["customer_id"]
    ]

    if order_id:
        return [
            order for order in customer_orders
            if order["order_id"] == order_id
        ]

    return customer_orders


def get_order_status(order_id: str, phone: str = "", email: str = ""):
    customer = verify_customer(phone, email)

    if not customer:
        return {
            "success": False,
            "message": "Please verify your identity using your registered phone or email."
        }

    orders = load_data("orders.json")

    for order in orders:
        if (
            order["order_id"] == order_id
            and order["customer_id"] == customer["customer_id"]
        ):
            return {"success": True, "order": order}

    return {
        "success": False,
        "message": "Order not found or does not belong to this customer."
    }


def update_order_status(
    order_id: str,
    status: str,
    employee_authorized: bool = False
):
    if employee_authorized is not True:
        return {
            "success": False,
            "message": "Only employees can update order status."
        }

    orders = load_data("orders.json")

    for order in orders:
        if order["order_id"] == order_id:
            order["status"] = status
            save_data("orders.json", orders)
            return {"success": True, "order": order}

    return {"success": False, "message": "Order not found."}
