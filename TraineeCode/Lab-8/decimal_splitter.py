class DecimalSplitter:
    """
    Method to get the whole number from a double
    """
    @staticmethod
    def get_whole(number):
        # Whole part is the integer portion
        return int(number)

    """
    Method to get the fractional part of a double number
    """
    @staticmethod
    def get_fraction(number):
        # Fractional part is number minus its integer part
        whole = int(number)
        return number - whole

    """
    Method to check if a given number is odd or even
    """
    @staticmethod
    def is_odd(number):
        # Use the integer part to determine odd/even
        whole = int(number)
        return whole % 2 != 0
