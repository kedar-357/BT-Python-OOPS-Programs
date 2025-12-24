"""
Class to represent employee information
"""
from address import Address


class Employee:
    def __init__(self, emp_id: int = 0, name: str = "", gender: str = "", address: Address | None = None):
        self.emp_id = emp_id
        self.name = name
        self.gender = gender
        self.address = address
