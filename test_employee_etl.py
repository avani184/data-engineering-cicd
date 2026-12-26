from employee_etl import (
    remove_duplicates,
    validate_employee_ids
)


def test_remove_duplicates():
    employee_ids = [101, 102, 101, 103]

    result = remove_duplicates(employee_ids)

    assert result == [101, 102, 103]


def test_validate_employee_ids():
    employee_ids = [101, -5, None, 102]

    result = validate_employee_ids(employee_ids)

    assert result == [101, 102]


def test_empty_employee_list():
    result = remove_duplicates([])

    assert result == []
