import os
import csv

def get_files_in_folder(folder_path, extension):
    """
    Возвращает список файлов с указанным расширением из папки.

    Args:
        folder_path (str): Путь к папке
        extension (str): Например, '.txt'

    Returns:
        list: Список имён файлов
    """
    files = []
    for filename in os.listdir(folder_path):
        if filename.endswith(extension) and os.path.isfile(os.path.join(folder_path, filename)):
            files.append(filename)
    
    return files


def read_text_file(filepath):
    """
    Читает содержимое текстового файла.

    Args:
        filepath (str): Путь к файлу

    Returns:
        str: Содержимое файла или сообщение об ошибке
    """
    try:
    
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except FileNotFoundError:
        return "Ошибка: Файл не найден"
    except UnicodeDecodeError:
        return "Ошибка: Неверная кодировка файла"


def write_text_file(filepath, text):
    """
    Создаёт текстовый файл и записывает в него текст.

    Args:
        filepath (str): Путь и имя файла для записи
        text (str): Текст для записи

    Returns:
        bool: True, если запись прошла успешно, иначе False
    """
    folder = os.path.dirname(filepath)
    if folder:
        os.makedirs(folder, exist_ok=True)
    
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(text)
        return True
    except Exception as e:
        print(f"Ошибка при записи файла {filepath}: {e}")
        return False


def read_csv_file(filepath):
    """
    Читает данные из CSV-файла и возвращает их в виде списка словарей.
    Эта функция корректно обрабатывает запятые внутри кавычек.

    Args:
        filepath (str): Путь к CSV-файлу.

    Returns:
        list: Список словарей, где каждый словарь представляет строку.
    """
    if not os.path.exists(filepath):
        print(f"Ошибка: Файл не найден по пути {filepath}")
        return []

    data = []
    try:
        with open(filepath, mode='r', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                cleaned_row = {key.strip(): value.strip() for key, value in row.items()}
                data.append(cleaned_row)
    except Exception as e:
        print(f"Произошла ошибка при чтении файла {filepath}: {e}")
        return []
    
    return data


def write_csv_file(filepath, headers, data):
    """
    Записывает данные в CSV-файл.

    Args:
        filepath (str): Путь к результатному CSV-файлу
        headers (list): Список заголовков столбцов
        data (list): Список строк данных (каждая строка - список значений)

    Returns:
        bool: True, если запись прошла успешно, иначе False
    """
    folder = os.path.dirname(filepath)
    if folder:
        os.makedirs(folder, exist_ok=True)
    
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(','.join(headers) + '\n')
            
            for row in data:
                file.write(','.join(str(v) for v in row) + '\n')
        
        return True
    except Exception as e:
        print(f"Ошибка при записи {filepath}: {e}")
        return False


