import numpy as np

salary = np.array([25000, 30000, 35000, 40000, 45000])

print("Average Salary:", np.mean(salary))
print("Highest Salary:", np.max(salary))
print("Lowest Salary:", np.min(salary))

increased_salary = salary * 1.10

print("Salary after 10% increase:", increased_salary)