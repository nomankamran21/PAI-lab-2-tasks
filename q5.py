employees = {
    101: {
        "name": "Ali",
        "department": "IT",
        "salary": 50000,
        "job_title": "Developer"
    },
    102: {
        "name": "Ahmed",
        "department": "HR",
        "salary": 60000,
        "job_title": "Manager"
    },
    103: {
        "name": "Sara",
        "department": "Finance",
        "salary": 55000,
        "job_title": "Accountant"
    }
}



def search_employee(employee_id):
    if employee_id in employees:
        print("Employee found:", employees[employee_id])
    else:
        print("Employee not found.")



def update_salary(employee_id, new_salary):
    if employee_id in employees:
        employees[employee_id]["salary"] = new_salary
        print("Salary updated successfully.")
    else:
        print("Employee not found.")



def add_employee(employee_id, name, department, salary, job_title):
    if employee_id not in employees:
        employees[employee_id] = {
            "name": name,
            "department": department,
            "salary": salary,
            "job_title": job_title
        }
        print("Employee added successfully.")
    else:
        print("Employee ID already exists.")


def remove_employee(employee_id):
    if employee_id in employees:
        del employees[employee_id]
        print("Employee removed successfully.")
    else:
        print("Employee not found.")




search_employee(102)

update_salary(102, 70000)

add_employee(104, "Hassan", "IT", 65000, "Software Engineer")

remove_employee(103)

print("\nUpdated Employee List:")
print(employees)