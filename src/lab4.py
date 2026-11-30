import re
from collections import Counter

# функції для базових операцій з рядками
def find_substring(text, substring):
    """
    Пошук підрядка в тексті.
    """
    return text.find(substring)

def replace_substring(text, old, new):
    """
    Заміна підрядка в тексті.
    """
    return text.replace(old, new)

def split_text(text, delimiter=' '):
    """
    Розділення тексту за роздільником.
    """
    return text.split(delimiter)

def format_string_f(name, age):
    """
    Форматування рядка з використанням f-string.
    """
    return f"Мене звати {name} і мені {age} років."

def format_string_method(name, age):
    """
    Форматування рядка з використанням методу .format().
    """
    return "Мене звати {} і мені {} років.".format(name, age)

# функції для роботи з регулярними виразами
def extract_emails(text):
    """
    Витяг email адрес з тексту.
    """
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    return re.findall(pattern, text)

def validate_phone_number(number):
    """
    Валідація українського телефонного номера (+380xxxxxxxxx).
    """
    pattern = r'^\+380\d{9}$'
    return bool(re.match(pattern, number))

def extract_hashtags(text):
    """
    Витяг хештегів з тексту.
    """
    pattern = r'#\w+'
    return re.findall(pattern, text)

def extract_mentions(text):
    """
    Витяг згадувань користувачів з тексту (@user).
    """
    pattern = r'@\w+'
    return re.findall(pattern, text)

# функції для аналізу тексту
def count_words(text):
    """
    Підрахунок кількості слів у тексті.
    """
    return len(re.findall(r'\b\w+\b', text))

def count_sentences(text):
    """
    Підрахунок кількості речень у тексті.
    """
    sentences = re.split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])

def word_frequency(text):
    """
    Підрахунок частоти слів у тексті.
    """
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words)

def analyze_text(text):
    """
    Комплексний аналіз тексту.
    """
    freq = word_frequency(text)
    return {
        'word_count': count_words(text),
        'sentence_count': count_sentences(text),
        'word_frequency': freq.most_common(5),
        'emails': extract_emails(text),
        'hashtags': extract_hashtags(text),
        'mentions': extract_mentions(text)
    }

def format_analysis_results(results):
    """Форматування результатів аналізу для зручного виведення."""
    output = "Результати аналізу тексту:\n"
    output += f"- Кількість слів: {results['word_count']}\n"
    output += f"- Кількість речень: {results['sentence_count']}\n"
    output += f"- Топ-5 найчастіших слів: {results['word_frequency']}\n"
    output += f"- Знайдені email: {results['emails']}\n"
    output += f"- Знайдені хештеги: {results['hashtags']}\n"
    output += f"- Знайдені згадування: {results['mentions']}\n"
    return output

# функція для вилучення даних
def extract_variant_data(text, variant_pattern):
    """Вилучає дані з тексту за допомогою патерну (ID-коди NeoTerra)."""
    return re.findall(variant_pattern, text)

# головна частина
def main():
    print("Ласкаво просимо до аналізатора тексту!")

    # текст про NeoTerra 
    text_to_analyze = """
    Вітаємо вас у NeoTerra 3000! Наше місто, засноване в 2150 році.
    Кожен житель NeoTerra має свій унікальний ID-код, наприклад NT3K-78901-XZ.
    Наші квантові комп'ютери, такі як QC-9000, обробляють петабайти даних.
    Транспортна система NeoTerra включає гіперлупи HY-400 та аерокари моделі AC-X1.
    Енергію місто отримує від термоядерних реакторів FR-1000.
    Email для зв'язку: info@neoterra3000.earth
    Телефон служби підтримки: +3000-555-NEO-TERRA
    Офіційний сайт: https://www.neoterra3000.earth
    #NeoTerra3000 #ФутуристичнеМісто
    """

    while True:
        try:
            print("\nОберіть опцію:")
            print("1. Аналіз тексту 'NeoTerra 3000'")
            print("2. Валідація телефонного номера")
            print("3. Вилучення ID-кодів (Варіант 3)")
            print("4. Вихід")
            choice = input("Ваш вибір: ")

            if choice == '1':
                results = analyze_text(text_to_analyze)
                print(format_analysis_results(results))

            elif choice == '2':
                phone = input("Введіть номер телефону для валідації (формат +380xxxxxxxxx): ")
                if validate_phone_number(phone):
                    print("Номер телефону валідний.")
                else:
                    print("Номер телефону невалідний.")

            elif choice == '3':
                # патерн для ID-кодів (типу NT3K-78901-XZ, QC-9000)
                pattern = r'\b[A-Z]{2,}[A-Za-z0-9-]*-\d+[A-Za-z0-9-]*\b'
                variant_data = extract_variant_data(text_to_analyze, pattern)
                print(f"Знайдені ID-коди: {variant_data}")

            elif choice == '4':
                print("Дякуємо за використання аналізатора!")
                break

            else:
                print("Невірний вибір. Спробуйте ще раз.")

        except Exception as e:
            print(f"Виникла помилка: {e}")

if __name__ == '__main__':
    main()
