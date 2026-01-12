class Person():
    def __init__(self,p_fname,p_lname,p_age):
        self.first_name = p_fname
        self.last_name = p_lname
        self.age = p_age

    def get_full_name(self):
        return "First Name: "+str(self.first_name)+"\n"+\
               "Last Name: "+str(self.last_name)+"\n"

    def get_age(self):
        return "Age: "+str(self.age)

class Employee(Person):
    def __init__(self,e_fname,e_lname,e_age,e_salary):
        self.salary = e_salary
        super().__init__(e_fname,e_lname,e_age)

    def get_employee_info(self):
        return "*******************\n"+\
               "Employee Info:\n"+\
               "*******************\n"+\
               super().get_full_name()+\
               super().get_age()+"\n"+\
               "Salary: "+str(self.salary)+"\n"+\
               "*******************\n"

    def set_salary(self,new_val):
        self.salary = new_val

e = Employee("lee","cooper",24,80000)
print(e.get_employee_info())
e.set_salary(80000)
print(e.get_employee_info())




        
