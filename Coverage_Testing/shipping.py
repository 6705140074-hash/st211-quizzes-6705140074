def calculate_shipping(weight, express=False):
    if weight <= 0:
        raise ValueError("Weight must be positive")

    cost = weight * 2

    if express:
        cost *= 1.5

    if weight > 100:
        cost += 50

    return cost


def free_shipping_eligible(order_total):
    return order_total >= 1000