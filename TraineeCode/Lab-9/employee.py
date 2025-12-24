from salary_calculator import SalaryCalculator
from role_builder import RoleBuilder


class Employee:
    def __init__(
        self,
        emp_id="",
        name="",
        basic=0.0,
        hra=0.0,
        allowance_percentage=0.0,
        role=0
    ):
        self.emp_id = emp_id
        self.name = name
        self.basic = float(basic)
        self.hra = float(hra)
        self.allowance_percentage = float(allowance_percentage)
        self.role = int(role)

    def get_salary(self):
        return SalaryCalculator.get_salary(self)

    def get_allowance(self):
        return SalaryCalculator.get_allowance(self)

    def get_role_description(self) -> str:
        # Delegates to RoleBuilder
        return RoleBuilder.get_role_description(self.role)
