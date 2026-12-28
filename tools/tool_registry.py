
from tools.customer_tools import (
    search_customer,
    create_customer,
    update_customer
)

from tools.service_tools import (
    get_services,
    get_available_slots
)

from tools.appointment_tools import (
    search_customer_appointments,
    book_appointment,
    reschedule_appointment,
    cancel_appointment
)

from tools.order_tools import (
    search_orders,
    get_order_status
)

from tools.notification_tools import (
    send_notification,
    send_confirmation,
    send_reminder
)

from tools.support_tools import (
    create_ticket,
    handoff_to_human
)

from tools.tool_logger import log_tool_call


RAW_TOOLS = {
    "search_customer": search_customer,
    "create_customer": create_customer,
    "update_customer": update_customer,
    "get_available_slots": get_available_slots,
    "search_customer_appointments": search_customer_appointments,
    "book_appointment": book_appointment,
    "reschedule_appointment": reschedule_appointment,
    "cancel_appointment": cancel_appointment,
    "search_orders": search_orders,
    "get_order_status": get_order_status,
    "send_notification": send_notification,
    "send_confirmation": send_confirmation,
    "send_reminder": send_reminder,
    "get_services": get_services,
    "create_ticket": create_ticket,
    "handoff_to_human": handoff_to_human
}

TOOLS = {
    name: log_tool_call(function)
    for name, function in RAW_TOOLS.items()
}
