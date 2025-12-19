import os

from file_utils import (
    get_files_in_folder,
    read_text_file,
    write_csv_file,
    read_csv_file,
    write_text_file
)

from text_utils import (
    count_words,
    count_unique_words,
    count_lines,
    get_most_common_words,
    calculate_ttr,
    find_longest_word,
    average_word_length
)


def analyze_single_text(filepath, filename):
    """
    Анализирует один текстовый файл и возвращает результаты в виде словаря.

    Args:
        filepath (str): Полный путь к файлу
        filename (str): Имя файла

    Returns:
        dict: Словарь с результатами анализа
    """
    
    text = read_text_file(filepath)

    word_count = count_words(text)
    unique_words = count_unique_words(text)
    lines_count = count_lines(text)
    ttr = calculate_ttr(text)
    avg_length = average_word_length(text)
    longest_word = find_longest_word(text)

    return {
        'filename': filename,
        'word_count': word_count,
        'unique_words': unique_words,
        'lines_count': lines_count,
        'ttr': ttr,
        'avg_length': avg_length,
        'longest_word': longest_word
    }


def analyze_corpus(corpus_folder):
    """
    Анализирует все текстовые файлы в папке и возвращает список результатов.

    Args:
        corpus_folder (str): Путь к папке с текстами

    Returns:
        list: Список словарей с результатами анализа
    """
    print("=" * 70)
    print("📊 Анализ корпуса текстов")
    print("=" * 70)

    files = get_files_in_folder(corpus_folder, '.txt')

    if not files:
        print("❌ Текстовые файлы не найдены в папке corpus/")
        return []

    print(f"\n🔍 Найдено файлов: {len(files)}")

    results = []
    data_for_csv = []

    for i, filename in enumerate(files, start=1):
        filepath = os.path.join(corpus_folder, filename)

        result = analyze_single_text(filepath, filename)
        results.append(result)

        data_for_csv.append([
            result['filename'],
            result['word_count'],
            result['unique_words'],
            result['lines_count'],
            round(result['ttr'], 3),
            round(result['avg_length'], 3)
        ])

        
        print(f"  ✓ Обработан файл {i}/{len(files)}: {filename}")

    results_folder = 'results'
    if not os.path.exists(results_folder):
        os.makedirs(results_folder)

    csv_path = os.path.join(results_folder, 'statistics.csv')
    write_csv_file(csv_path, [
        'filename',
        'word_count',
        'unique_words',
        'lines_count',
        'ttr',
        'avg_length'
    ], data_for_csv)

    print(f"\n✓ CSV-файл сохранён: {csv_path}")

    return results


def generate_report(results, metadata):
    """
    Генерирует текстовый отчёт с объединением данных анализа и метаданных.

    Args:
        results (list): Список словарей с результатами анализа
        metadata (list): Список словарей с метаданными о текстах

    Returns:
        str: Текстовый отчёт
    """
    metadata_map = {item['filename']: item for item in metadata}

    report_lines = []
    report_lines.append("=" * 70)
    report_lines.append("📊 ОТЧЁТ ПО АНАЛИЗУ КОРПУСА ТЕКСТОВ")
    report_lines.append("=" * 70)

    report_lines.append("\n📈 ОБЩАЯ СТАТИСТИКА:")
    report_lines.append("-" * 70)

    total_files = len(results)
    total_words = sum(r['word_count'] for r in results)
    total_unique = sum(r['unique_words'] for r in results)
    avg_ttr = sum(r['ttr'] for r in results) / len(results) if results else 0

    report_lines.append(f"  Всего текстов в корпусе: {total_files}")
    report_lines.append(f"  Всего слов: {total_words}")
    report_lines.append(f"  Всего уникальных слов: {total_unique}")
    report_lines.append(f"  Средний Type-Token Ratio (TTR): {round(avg_ttr, 3)}")

    report_lines.append("\n📄 ДЕТАЛЬНАЯ СТАТИСТИКА ПО ФАЙЛАМ:")
    report_lines.append("-" * 70)

    for i, result in enumerate(results, start=1):
        filename = result['filename']
        meta = metadata_map.get(filename, {})

        report_lines.append(f"\n{i}. {filename}")
        report_lines.append(f"   Название: {meta.get('title', 'Неизвестно')}")
        report_lines.append(f"   Автор: {meta.get('author', 'Неизвестен')}")
        report_lines.append(f"   Год: {meta.get('year', 'N/A')}")
        report_lines.append(f"   Слов: {result['word_count']}")
        report_lines.append(f"   Уникальных слов: {result['unique_words']}")
        report_lines.append(f"   TTR: {result['ttr']}")
        report_lines.append(f"   Среднее длина слова: {result['avg_length']}")
        report_lines.append(f"   Самое длинное слово: {result['longest_word']}")

    report_lines.append("\n" + "=" * 70)
    report_lines.append("📌 ВЫВОДЫ И ИНТЕРПРЕТАЦИЯ:")
    report_lines.append("=" * 70)

    max_ttr_result = max(results, key=lambda x: x['ttr'])
    min_ttr_result = min(results, key=lambda x: x['ttr'])

    max_avg_length = max(results, key=lambda x: x['avg_length'])
    min_avg_length = min(results, key=lambda x: x['avg_length'])

    report_lines.append(f"\n1. Лексическое разнообразие:")
    report_lines.append(
        f"   • Максимальное разнообразие: {max_ttr_result['filename']} "
        f"(TTR = {max_ttr_result['ttr']})"
    )
    report_lines.append(
        f"   • Минимальное разнообразие: {min_ttr_result['filename']} "
        f"(TTR = {min_ttr_result['ttr']})"
    )

    report_lines.append(f"\n2. Длина слов:")
    report_lines.append(
        f"   • Максимальная средняя длина: {max_avg_length['filename']} "
        f"({max_avg_length['avg_length']} символов)"
    )
    report_lines.append(
        f"   • Минимальная средняя длина: {min_avg_length['filename']} "
        f"({min_avg_length['avg_length']} символов)"
    )

    report_lines.append(f"\n3. Общие наблюдения:")
    report_lines.append(
        f"   • Средний TTR всего корпуса составляет {round(avg_ttr, 3)}, "
        f"что указывает на {'высокое' if avg_ttr > 0.6 else 'среднее'} "
        f"лексическое разнообразие текстов."
    )
    report_lines.append(
        f"   • Всего в корпусе проанализировано {total_words} слов "
        f"и найдено {total_unique} уникальных слов."
    )

    report_lines.append("\n" + "=" * 70)

    return "\n".join(report_lines)


def main():
    """
    Главная функция программы.
    Выполняет полный цикл анализа: загрузка → анализ → генерация отчёта.
    """
    
    results = analyze_corpus('corpus')

    if not results:
        print("\n❌ Ошибка: не удалось проанализировать корпус")
        return

   
    metadata_path = 'data/metadata.csv'
    metadata = read_csv_file(metadata_path)

    if not metadata:
        print(f"\n⚠️ Предупреждение: метаданные не найдены в {metadata_path}")
        print("   Отчёт будет неполным, но анализ продолжится...")
        metadata = []

    
    report = generate_report(results, metadata)

    
    results_folder = 'results'
    if not os.path.exists(results_folder):
        os.makedirs(results_folder)

    report_path = os.path.join(results_folder, 'report.txt')
    write_text_file(report_path, report)

    print(f"\n✓ Текстовый отчёт сохранён: {report_path}")

    print("\n" + report)


if __name__ == "__main__":
    main()