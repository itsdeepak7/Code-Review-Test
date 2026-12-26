
def divide(a, b):
    return a / b


def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)


def get_user_discount(price, discount):
    return price - (price * discount)


def find_maximum(numbers):
    maximum = 0
    for number in numbers:
        if number > maximum:
            maximum = number
    return maximum
