from Company.employee import employee_details
from Company.employee import calculate_salary

from Company.finance import calculate_tax
from Company.finance import calculate_bonus


# Employee information
employee = employee_details(
    "James", 30, "Data Analytics"
)

# Salary calculation
salary = calculate_salary(40000, 10000)

# Tax calculation
tax = calculate_tax(salary)

# Bonus calculation
bonus = calculate_bonus(salary)


# Final report
print("EMPLOYEE REPORT")
print("---------------------")

print("Employee:", employee)
print("Total Salary:", salary)
print("Tax:", tax)
print("Bonus:", bonus)

print("Net Salary after Tax:", salary - tax)
print("Total Compensation:", salary - tax + bonus)
