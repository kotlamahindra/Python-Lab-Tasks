def find_employee(employees, target_id):
    for employee in employees:
        if employee['id'] == target_id:
            return employee
    return None
employees = [
    {'id': 1, 'name': 'NIK', 'department': 'CSE'},
    {'id': 2, 'name': 'BOB', 'department': 'ARTS'},
    {'id': 3, 'name': 'MAHI', 'department': 'CSE'},
]
print(find_employee(employees, 2 ))  