from typeguard import value


class Classifier:
    def sign(self, value):
        if value > 0:
            return 1
        elif value == 0:
            return 0
        else:
            return -1
        # Return -1, 0, or 1 based on value.
        pass

    def absolute_value(self, value):
        if value >= 0:
            return value
        else:
            return value * -1
        # Return value without its sign.
        pass

    def max_of_two(self, a, b):
        return max(a,b)
        # Return the larger value.
        pass

    def grade(self, score):
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
        # Return A for scores of 90 or more.
        # Return B for scores of 80 or more.
        # Return C for scores of 70 or more.
        # Return D for scores of 60 or more.
        # Return F for lower scores.
        pass

    def fizz_buzz(self, value):
        if value % 3 == 0 and value % 5 == 0:
            return "FizzBuzz"
        elif value % 3 == 0:
            return "Fizz"
        elif value % 5 == 0:
            return "Buzz"
        else:
            return value
        # Return FizzBuzz for multiples of 3 and 5.
        # Return Fizz for multiples of 3.
        # Return Buzz for multiples of 5.
        # Return the value otherwise.
        pass

    def classify_temperature(self, temperature):
        if temperature < 15:
            return "cold"
        elif temperature >= 25:
            return "hot"
        else:
            return "warm"
        # Return cold below 15, warm from 15 to below 25, hot from 25 up.
        pass

    def clamp_to_limit(self, value, limit):
        if value > limit:
            return limit
        else:
            return value
        # If value is greater than limit, replace it with limit. Return value.
        # A single if without else - nothing happens when the condition is False.
        pass

    def is_leap_year(self, year):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return True
        else:
            return False
        # Return True for years divisible by 4, except years divisible by 100 that are not divisible by 400.
        # Use one condition combining and/or/not.
        pass

    def ticket_price(self, age, is_student):
        if age < 18:
            return 5
        else:
            if is_student:
                return 10
            else:
                return 20
        # Return 5 for age below 18. Otherwise check is_student inside that branch (nested if):
        # return 10 for students and 20 for everyone else.
        pass

    def http_status(self, code):
        match code:
            case 200:
                return "OK"
            case 404:
                return "Not Found"
            case 500 | 502 | 503:
                return "Server Error"
            case c if 400 <= c < 500:
                return "Client Error"
            case _:
                return "Unknown"
        # Use match/case: 200 -> "OK", 404 -> "Not Found", 500 | 502 | 503 -> "Server Error",
        # any other code from 400 to 499 -> "Client Error" (a case with a guard: case c if ...),
        # anything else -> "Unknown" (the wildcard case _).
        pass
