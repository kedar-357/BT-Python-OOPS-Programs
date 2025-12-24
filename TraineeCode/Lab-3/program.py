from employee import Employee
from address import Address


class Program:
    @staticmethod
    def main(args):
        emp = Employee()
        Program.store_data(emp)
        Program.show_data(emp)

    @staticmethod
    def store_data(emp: Employee):
        # Store employee data
        emp.emp_id = 101
        emp.name = "Nitesh"
        emp.gender = "Male"

        # Store address data inside an Address object
        addr = Address()
        addr.addr1 = "12, First Main"
        addr.addr2 = "Jayanagar"
        addr.city = "Bengaluru"
        addr.pincode = "560041"

        # Attach address object to employee
        emp.address = addr

    @staticmethod
    def show_data(emp: Employee):
        # Display the employee information
        print("Employee Id : ", emp.emp_id)
        print("Employee Name : ", emp.name)
        print("Employee Gender : ", emp.gender)

        print("Employee Address : --------------")
        print("Address 1 : ", emp.address.addr1)
        print("Address 2 : ", emp.address.addr2)
        print("City : ", emp.address.city)
        print("PinCode : ", emp.address.pincode)
        print("----------------------------------")


if __name__ == "__main__":
    Program.main([])
