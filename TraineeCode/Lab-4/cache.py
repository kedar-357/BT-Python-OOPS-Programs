class Cache:
    _MAX_CAPACITY = 0

    """
    Static method to get the maximum capacity of the cache
    """
    @staticmethod
    def get_max_capacity():
        # Initialize only once
        if Cache._MAX_CAPACITY == 0:
            # Take input from user the first time
            value = int(input("Enter max cache capacity: "))
            Cache._MAX_CAPACITY = value

        print("Returning MAX_CAPACITY")
        return Cache._MAX_CAPACITY
