class SalaryCalculator:
    """
    Method to calculate the salary of an employee
    """
    @staticmethod
    def get_salary(emp):
        basic = emp.basic
        hra = emp.hra
        allowance = SalaryCalculator.get_allowance(emp)
        salary = basic + hra + allowance
        return salary

    """
    Method to get the allowance for an employee based on the percentage
    """
    @staticmethod
    def get_allowance(emp):
        allowance = emp.basic * emp.allowance_percentage / 100.0
        return allowance
