class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("Employee Name:", self.getName())
        print("Age:", self.getAge())
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("Patient Name:", self.getName())
        print("Age:", self.getAge())
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)

e_name = input("Enter employee name: ")
e_age = int(input("Enter employee age: "))
e_id = input("Enter employee ID: ")
e_dept = input("Enter department: ")
emp = Employee(e_name, e_age, e_id, e_dept)

p_name = input("Enter patient name: ")
p_age = int(input("Enter patient age: "))
p_id = input("Enter patient ID: ")
p_disease = input("Enter disease: ")
pat = Patient(p_name, p_age, p_id, p_disease)

print("\n--- Employee Details ---")
emp.getEmployeeDetails()
print("\n--- Patient Details ---")
pat.getPatientDetails()
