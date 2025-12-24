from employee_report import EmployeeReport
from role_builder import RoleBuilder
from roles import Roles
from employee import Employee


class Program:
    @staticmethod
    def main(args):
        employees = [None] * 4

        print("Enter employee information")

        for i in range(len(employees)):
            print("Employee No : " + str(i + 1))

            # create empty instance (extension of Lab 10 allows this)
            emp = Employee()

            print("Id : ")
            emp.emp_id = input().strip()

            print("Name : ")
            emp.name = input().strip()

            print("Basic : ")
            emp.basic = float(input().strip())

            print("HRA : ")
            emp.hra = float(input().strip())

            print("Percentage of Allowance : ")
            emp.allowance_percentage = float(input().strip())

            print("Enter Role Id : ")
            print(str(Roles.DEVELOPER) + ". " + RoleBuilder.get_role_description(Roles.DEVELOPER))
            print(str(Roles.TEST_ENGINEER) + ". " + RoleBuilder.get_role_description(Roles.TEST_ENGINEER))
            print(str(Roles.SR_DEVELOPER) + ". " + RoleBuilder.get_role_description(Roles.SR_DEVELOPER))
            print(str(Roles.DESIGNER) + ". " + RoleBuilder.get_role_description(Roles.DESIGNER))
            emp.role = int(input().strip())

            employees[i] = emp

        print("Enter the date of the report (dd/mm/yyyy) : ")
        report_date = input().strip()

        # EmployeeReport constructed with dt_report
        report = EmployeeReport(report_date)

        report.display_employees(employees)

        input()


if __name__ == "__main__":
    import sys
    Program.main(sys.argv[1:])
