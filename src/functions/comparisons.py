def is_equal(a, b):
    return a==b
    # Check if a is equal to b.
    pass


def is_greater(a, b):
    return a > b
    # Check if a is greater than b.
    pass


def is_less(a, b):
    return a < b
    # Check if a is less than b.
    pass


def is_between(value, lower, upper):
    if lower <= value <= upper:
        return True
    else:
        return False
    # Check if value is between lower and upper, including both ends.
    pass


def compare(a, b):
    if a < b:
        return "less"
    elif a == b:
        return "equal"
    elif a > b:
        return "greater"
    # Return whether a is less than, equal to, or greater than b.
    pass


def are_all_equal(values):
    return all(v == values [0] for v in values)
    # Check if all values are the same.
    pass


def max_of_three(a, b, c):
    return max(a, b, c)
    # Return the largest of the three values.
    pass
