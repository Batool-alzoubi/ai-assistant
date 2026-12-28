import json
import os
from datetime import datetime
from functools import wraps

LOG_DIR = "conversations"
LOG_FILE = os.path.join(LOG_DIR, "tool_calls.jsonl")


def log_tool_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)

        os.makedirs(LOG_DIR, exist_ok=True)

        record = {
            "timestamp": datetime.now().isoformat(),
            "tool": function.__name__,
            "inputs": {
                "args": args,
                "kwargs": kwargs
            },
            "result": result
        }

        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(
                json.dumps(record, ensure_ascii=False, default=str) + "\n"
            )

        return result

    return wrapper