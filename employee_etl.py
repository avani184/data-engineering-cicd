def remove_duplicates(employee_ids):
    return list(dict.fromkeys(employee_ids))


def validate_employee_ids(employee_ids):
    valid_ids = []

    for emp_id in employee_ids:
        if isinstance(emp_id, int) and emp_id > 0:
            valid_ids.append(emp_id)

    return valid_ids


employees = [101, 102, -5, 103, 101, None, 102]

valid_employees = validate_employee_ids(employees)

cleaned_employees = remove_duplicates(valid_employees)

print(cleaned_employees)
