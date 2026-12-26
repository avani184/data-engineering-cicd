def remove_duplicates(employee_ids):
    return list(dict.fromkeys(employee_ids))


employees = [101, 102, 103, 101, 102]

cleaned_employees = remove_duplicates(employees)

print(cleaned_employees)
