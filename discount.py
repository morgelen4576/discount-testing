"""Калькулятор скидок.

Программа запрашивает цену товара и количество, вычисляет сумму заказа
и применяет скидку согласно спецификации.
"""

# Пороги суммы заказа (руб.)
THRESHOLD_1 = 100
THRESHOLD_2 = 500
THRESHOLD_3 = 1000

# Проценты скидок
DISCOUNT_0 = 0
DISCOUNT_5 = 5
DISCOUNT_10 = 10
DISCOUNT_15 = 15

PERCENT_BASE = 100
OUTPUT_PRECISION = 2


def get_discount(order_sum: float) -> float:
    """Возвращает процент скидки в зависимости от суммы заказа."""
    if order_sum >= THRESHOLD_3:
        return DISCOUNT_15
    elif order_sum >= THRESHOLD_2:
        return DISCOUNT_10
    elif order_sum >= THRESHOLD_1:
        return DISCOUNT_5
    else:
        return DISCOUNT_0


def calculate_final_sum(price: float, count: int) -> float:
    """Вычисляет итоговую сумму с учётом скидки."""
    order_sum = price * count
    discount = get_discount(order_sum)
    return order_sum - order_sum * discount / PERCENT_BASE


def read_positive_float(prompt: str) -> float:
    """Читает положительное число с повторным вводом при ошибке."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Ошибка: введите число.")
            continue
        if value <= 0:
            print("Ошибка: значение должно быть положительным.")
            continue
        return value


def read_positive_int(prompt: str) -> int:
    """Читает положительное целое число с повторным вводом при ошибке."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value <= 0:
            print("Ошибка: значение должно быть положительным.")
            continue
        return value


def main() -> None:
    """Точка входа программы."""
    price = read_positive_float("Введите цену: ")
    count = read_positive_int("Введите количество: ")
    final_sum = calculate_final_sum(price, count)
    print(f"Сумма со скидкой: {final_sum:.{OUTPUT_PRECISION}f}")


if __name__ == "__main__":
    main()
