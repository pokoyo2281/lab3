
from decorators import log_execution


@log_execution
def calculate_sum(a, b):
    result = a + b
    print(f"Сума чисел {a} і {b} дорівнює: {result}")
    return result


# Точка входу
if __name__ == "__main__":
    calculate_sum(2, 3)
