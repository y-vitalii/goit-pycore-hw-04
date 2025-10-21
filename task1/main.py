def total_salary(path: str):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            salaries = file.readlines()
            total = 0

            if not salaries:
                return 'File is empty' 

            for salaryData in salaries:
                name, emount = salaryData.strip().split(',')
                if emount:
                    total += int(emount)

            return (total, total // len(salaries))
    except FileNotFoundError:
        return 'File not found'
    except Exception as e:
        return f'Exception {e}'