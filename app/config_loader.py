import json
import os


def load_config(config_path: str = os.path.join("config", "config.json")) -> dict:
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Конфигурация файлы табылмады: {config_path}")
    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)