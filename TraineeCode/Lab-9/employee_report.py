class EmployeeReport:
    """
    Property of the class
    """
    def __init__(self, dt_report: str = ""):
        # parameterized constructor for report date
        self.report_date = dt_report

    def print_line(self):
        print("---------------------------------------------------------------------------")

    def display_header(self):
        self.print_line()
        print("EMPLOYEE REPORT\t\t\t\t")
        print("Date : " + self.report_date)
        self.print_line()

    def display_footer(self, count):
        self.print_line()
        print("Total Employees : " + str(count))
        self.print_line()

    """
    Method to display employees information
    """
    def display_employees(self, employees):
        self.display_header()

        print("EMP_ID\tNAME\tROLE\t\tBASIC\tHRA\tALLOW\tSALARY")
        self.print_line()

        non_null_emps = [e for e in employees if e is not None]

        for emp in non_null_emps:
            # role_desc now comes from Employee.get_role_description()
            role_desc = emp.get_role_description()
            allowance = emp.get_allowance()
            salary = emp.get_salary()

            print(
                f"{emp.emp_id}\t{emp.name}\t{role_desc}\t"
                f"{emp.basic:.2f}\t{emp.hra:.2f}\t{allowance:.2f}\t{salary:.2f}"
            )

        self.display_footer(len(non_null_emps))
