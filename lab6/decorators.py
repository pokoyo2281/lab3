
import logging
from functools import wraps

# Налаштування логування
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Початок виконання функції: {func.__name__}")

        result = func(*args, **kwargs)

        print("Функція завершила роботу без помилок")
        logging.info(f"Функція {func.__name__} завершила роботу")

        return result

    return wrapper
