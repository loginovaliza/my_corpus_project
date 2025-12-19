import re
from collections import Counter


def count_words(text):
    """
    Подсчитывает количество слов в тексте.

    Args:
        text (str): Текст для анализа

    Returns:
        int: Количество слов
    """
    
    if not text:
        return 0
    
    words = text.split()
    return len(words)


def count_unique_words(text):
    """
    Подсчитывает количество уникальных слов в тексте.
    
    Слова приводятся к нижнему регистру для правильного подсчёта
    (чтобы "Слово" и "слово" считались одним словом).

    Args:
        text (str): Текст для анализа

    Returns:
        int: Количество уникальных слов
    """
    
    if not text:
        return 0

    text_lower = text.lower()
    words = text_lower.split()
    unique_words = set(words)
    
    return len(unique_words)


def count_lines(text):
    """
    Подсчитывает количество строк в тексте.

    Args:
        text (str): Текст для анализа

    Returns:
        int: Количество строк
    """
    if not text:
        return 0
    lines = text.split('\n')
    return len(lines)


def calculate_ttr(text):
    """
    Вычисляет Type-Token Ratio (TTR) - отношение уникальных слов ко всем словам.
    
    TTR показывает лексическое разнообразие текста.
    Args:
        text (str): Текст для анализа

    Returns:
        float: Значение TTR (от 0 до 1), округленное до 3 знаков
    """
    unique_count = count_unique_words(text)
    total_count = count_words(text)
    if total_count == 0:
        return 0.0
    ttr = unique_count / total_count
    return round(ttr, 3)


def find_longest_word(text):
    """
    Находит самое длинное слово в тексте.
    
    Использует регулярное выражение для корректного извлечения слов
    (без пунктуации и специальных символов).

    Args:
        text (str): Текст для анализа

    Returns:
        str: Самое длинное слово, или пустая строка если текст пуст
    """
    if not text:
        return ""
    words = re.findall(r'\b\w+\b', text)
    if not words:
        return ""
    longest_word = max(words, key=len)
    
    return longest_word


def average_word_length(text):
    """
    Вычисляет среднюю длину слова в тексте.

    Args:
        text (str): Текст для анализа

    Returns:
        float: Средняя длина слова, округленная до 3 знаков
    """
    if not text:
        return 0.0
    words = text.split()
    if len(words) == 0:
        return 0.0
    total_length = sum(len(word) for word in words)
    avg_length = total_length / len(words)
    return round(avg_length, 3)


def get_most_common_words(text, n=10):
    """
    Находит топ-N наиболее частых слов в тексте.
    
    Перед подсчётом удаляет пунктуацию и приводит слова к нижнему регистру.

    Args:
        text (str): Текст для анализа
        n (int): Количество слов в топе (по умолчанию 10)

    Returns:
        list: Список кортежей (слово, частота) в порядке убывания частоты
    """
    if not text:
        return []
    text_lower = text.lower()
    punctuation = "!':;-,.?()\"[]{}/<>|\\@#$%^&*+=~`"
    for char in punctuation:
        text_lower = text_lower.replace(char, " ")
    words = text_lower.split()
    words = [word for word in words if word]
    if not words:
        return []
    word_frequency = Counter(words)
    return word_frequency.most_common(n)
