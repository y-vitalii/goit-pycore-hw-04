from task1 import total_salary
from task2 import get_cats_info

print('Task 1')
total, average = total_salary("./task1/salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")


print('Task 2')
cats_info = get_cats_info("./task2/cats_file.txt")
print(cats_info)