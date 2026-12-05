class Comparator:
    def is_equal(self, a, b):
        return a == b
        # Check if a is equal to b.
        pass

    def is_greater(self, a, b):
        return a > b
        # Check if a is greater than b.
        pass

    def is_less(self, a, b):
        return a < b
        # Check if a is less than b.
        pass

    def is_between(self, value, lower, upper):
        if lower <= value <= upper:
            return True
        else:
            return False
        # Check if value is between lower and upper, including both ends.
        pass

    def compare(self, a, b): 
        if a < b:
            return "less"
        elif a == b:
            return "equal"
        elif a > b:
            return "greater"
        # Return whether a is less than, equal to, or greater than b.
        pass

    def are_all_equal(self, values):
        return all(v == values [0] for v in values)
        # Check if all values are the same.
        pass

    def max_of_three(self, a, b, c):
        return max(a, b, c)
        # Return the largest of the three values.
        pass
