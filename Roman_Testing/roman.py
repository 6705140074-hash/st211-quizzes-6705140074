def integer_to_roman(number):
    if type(number) is not int:
        raise TypeError("Number must be an integer")

    if not 1 <= number <= 3999:
        raise ValueError("Number must be between 1 and 3999")

    values = [
        (1000, "M"), (900, "CM"),
        (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"),
        (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"),
        (5, "V"), (4, "IV"),
        (1, "I")
    ]

    result = ""

    for value, symbol in values:
        while number >= value:
            result += symbol
            number -= value

    return result


def roman_to_integer(roman):
    if not isinstance(roman, str):
        raise TypeError("Input must be a string")

    roman = roman.upper()

    values = {
        "I": 1, "V": 5, "X": 10,
        "L": 50, "C": 100,
        "D": 500, "M": 1000
    }

    if not roman or any(char not in values for char in roman):
        raise ValueError("Invalid Roman numeral")

    total = 0
    previous = 0

    for char in reversed(roman):
        current = values[char]

        if current < previous:
            total -= current
        else:
            total += current

        previous = current

    if integer_to_roman(total) != roman:
        raise ValueError("Invalid Roman numeral format")

    return total