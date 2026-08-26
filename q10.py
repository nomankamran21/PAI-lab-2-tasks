employees = [
    ("E101", "Ali", "IT", 85000),
    ("E102", "Sara", "HR", 75000),
    ("E103", "Ahmed", "IT", 95000),
    ("E104", "Zain", "Finance", 90000)
]

emp_dict = {
    emp[0]: {"name": emp[1], "department": emp[2], "salary": emp[3]}
    for emp in employees
}

it_employees = [emp["name"] for emp in emp_dict.values() if emp["department"] == "IT"]
print("IT Department Employees:", it_employees)

total_salary = sum(emp["salary"] for emp in emp_dict.values())
avg_salary = total_salary / len(emp_dict)
print(f"Average Salary: {avg_salary:.2f}")

highest_emp = max(emp_dict.values(), key=lambda emp: emp["salary"])
print(f"Highest Paid Employee: {highest_emp['name']} ({highest_emp['salary']})")

departments = set(emp["department"] for emp in emp_dict.values())
print("Existing Departments:", departments)

dept_counts = {}
for emp in emp_dict.values():
    dept = emp["department"]
    dept_counts[dept] = dept_counts.get(dept, 0) + 1
print("Employees per Department:", dept_counts)

lookup_id = "E103"
if lookup_id in emp_dict:
    print(f"\nDirect Lookup ({lookup_id}):", emp_dict[lookup_id])