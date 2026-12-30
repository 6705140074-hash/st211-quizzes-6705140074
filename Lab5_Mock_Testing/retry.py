def charge_with_retry(gateway, amount, max_attempts=3):
    if max_attempts < 1:
        raise ValueError("At least one attempt is required")

    for attempt in range(max_attempts):
        try:
            return gateway.charge(amount)
        except ConnectionError:
            if attempt == max_attempts - 1:
                raise