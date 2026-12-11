import os
from datetime import datetime


def write_log(message: str, log_dir: str = "logs", filename: str = "app.log") -> str:
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, filename)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] {message}"

    with open(log_path, "a", encoding="utf-8") as file:
        file.write(formatted + "\n")

    return formatted