def get_cats_info(path: str):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            cats = file.readlines()
            result = []
            for cat in cats:
                try:
                    id, name, age = cat.strip().split(',')
                    cat = {"id": id, "name": name, "age": age}
                    result.append(cat)
                except:
                    continue    
            
            return result
    except FileNotFoundError:
        return 'File not found'
    except Exception as e:
        return f'Exception {e}'    