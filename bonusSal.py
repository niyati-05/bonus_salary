import sys

if len(sys.argv) == 2:
    script_name = sys.argv[0]
    empSalary = int(sys.argv[1])
else:
    script_name = sys.argv[0]
    empSalary = 50000
bonus = empSalary* 0.10
totalSalary = empSalary + bonus
print(f"Employee Salary: {empSalary}")
print(f"Bonus: {bonus}")
print(f"Total Salary: {totalSalary}")
