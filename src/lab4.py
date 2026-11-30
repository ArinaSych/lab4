"""
Лабораторна робота № 4: Обробка рядків та регулярні вирази
Варіант 3:
1. Парсинг CSV-файлу: розділення даних на колонки, обробка значень. 
2. Версії нейромережі (наприклад, NT-Net v5.3). 
"""


import re
import csv
from collections import Counter

# === Функції для базових операцій з рядками ===
def find_substring(text, substring):
    """
    Пошук підрядка в тексті.
    Повертає індекс першого входження або -1, якщо підрядок не знайдено.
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

# === Функції для роботи з регулярними виразами ===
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

# === Функції для аналізу тексту ===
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
    """
    Форматування результатів аналізу для зручного виведення.
    """
    output = "Результати аналізу тексту:\n"
    output += f"- Кількість слів: {results['word_count']}\n"
    output += f"- Кількість речень: {results['sentence_count']}\n"
    output += f"- Топ-5 найчастіших слів: {results['word_frequency']}\n"
    output += f"- Знайдені email: {results['emails']}\n"
    output += f"- Знайдені хештеги: {results['hashtags']}\n"
    output += f"- Знайдені згадування: {results['mentions']}\n"
    return output

# === 1. Варіант 3, Парсинг CSV-файлу ===
def parse_csv(csv_text):
    """
    Парсинг CSV-тексту: розділення на колонки та обробка значень.
    """
    lines = csv_text.strip().split('\n')
    headers = [h.strip() for h in lines[0].split(',')]
    data = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(',')]
        row = {}
        for i in range(len(headers)):
            row[headers[i]] = values[i] if i < len(values) else ""
        data.append(row)
    return headers, data

# === 2. варіант 3, Версії нейромережі  ===
def extract_network_versions(text):
    """
    Витяг версій нейромережі (наприклад, NT-Net v5.3).
    """
    pattern = r'\b[A-Za-z]+(?:-[A-Za-z]+)?\s+v\d+\.\d+\b'
    return re.findall(pattern, text)

# === Головна програма ===
def main():
    print("Ласкаво просимо до аналізатора!")
    
    # Текст NeoTerra 
    text_to_analyze = """
    Вітаємо вас у NeoTerra 3000! Наше місто, засноване в 2150 році.
    Кожен житель NeoTerra має свій унікальний ID-код, наприклад NT3K-78901-XZ.
    Наші квантові комп'ютери, такі як QC-9000, обробляють петабайти даних.
    Для зв'язку використовується нейромережа NT-Net v5.3, що дозволяє обмінюватися думками.
    Email для зв'язку: info@neoterra3000.earth
    Телефон служби підтримки: +3000-555-NEO-TERRA
    #NeoTerra3000 #ФутуристичнеМісто
    """
    
    # CSV-текст
    csv_text = """id,model,version,status
1,NT-Net,v5.3,active
2,QC-9000,v1.0,active
3,NT-Net,v5.4,testing"""
    
    while True:
        try:
            print("\nОберіть опцію:")
            print("1. Аналіз тексту 'NeoTerra 3000'")
            print("2. Валідація телефону")
            print("3. Парсинг CSV-файлу")
            print("4. Витяг версій нейромережі")
            print("5. Вихід")
            choice = input("Ваш вибір: ")

            if choice == '1':
                results = analyze_text(text_to_analyze)
                print(format_analysis_results(results))

            elif choice == '2':
                phone = input("Введіть номер телефону (+380...): ")
                if validate_phone_number(phone):
                    print("Номер валідний.")
                else:
                    print("Номер невалідний.")

            elif choice == '3':
                headers, data = parse_csv(csv_text)
                print(f"Колонки: {headers}")
                for row in data:
                    print(row)

            elif choice == '4':
                versions = extract_network_versions(text_to_analyze)
                print(f"Знайдені версії: {versions}")

            elif choice == '5':
                print("Дякуємо за використання!")
                break
            else:
                print("Невірний вибір.")

        except Exception as e:
            print(f"Помилка: {e}")

if __name__ == '__main__':
    main()
