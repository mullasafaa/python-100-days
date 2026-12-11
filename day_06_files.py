
import json
import csv


def employee_process():
    try:
        # Step 1: Read and load JSON file
        with open("employees.json", "r") as file:
            emp_json = json.load(file)

        # Step 2: Filter employees with salary > 5500
        high_salary = []

        for employee in emp_json:
            if employee["salary"] > 5500:
                high_salary.append(employee)

        # Step 3: Write filtered employees into CSV
        with open("high_salary.csv", "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["id", "name", "salary"]
            )

            writer.writeheader()
            writer.writerows(high_salary)

        print(f"Successfully processed {len(high_salary)} employees.")

    except FileNotFoundError:
        print("Error: Employees JSON file not found.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")

    except KeyError as e:
        print(f"Error: Missing employee field {e}.")

    except (TypeError, ValueError) as e:
        print(f"Error: Invalid employee data: {e}")


if __name__ == "__main__":
    employee_process()
