class Employee:
    def __init__(self):
        self.empId = None
        self.empName = None

    def setEmpId(self, empId):
        self.empId = empId

    def getEmpId(self):
        return self.empId

    def setEmpName(self, empName):
        self.empName = empName

    def getEmpName(self):
        return self.empName


class RegularEmployee(Employee):
    def __init__(self):
        super().__init__()
        self.salary = None
        self.bonus = None

    def setSalary(self, salary):
        self.salary = salary

    def getSalary(self):
        return self.salary

    def setBonus(self, bonus):
        self.bonus = bonus

    def getBonus(self):
        return self.bonus


class ContractEmployee(Employee):
    def __init__(self):
        super().__init__()
        self.payPerHour = None
        self.contractPeriod = None

    def setPayPerHour(self, payPerHour):
        self.payPerHour = payPerHour

    def getPayPerHour(self):
        return self.payPerHour

    def setContractPeriod(self, contractPeriod):
        self.contractPeriod = contractPeriod

    def getContractPeriod(self):
        return self.contractPeriod


reg_emp = RegularEmployee()
reg_emp.setEmpId(101)
reg_emp.setEmpName("Amit")
reg_emp.setSalary(60000)
reg_emp.setBonus(5000)

con_emp = ContractEmployee()
con_emp.setEmpId(201)
con_emp.setEmpName("Priya")
con_emp.setPayPerHour(500)
con_emp.setContractPeriod("6 Months")

print("Regular Employee Details:")
print("ID:", reg_emp.getEmpId())
print("Name:", reg_emp.getEmpName())
print("Salary:", reg_emp.getSalary())
print("Bonus:", reg_emp.getBonus())

print("\nContract Employee Details:")
print("ID:", con_emp.getEmpId())
print("Name:", con_emp.getEmpName())
print("Pay Per Hour:", con_emp.getPayPerHour())
print("Contract Period:", con_emp.getContractPeriod())
