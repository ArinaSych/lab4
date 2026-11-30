import unittest
import sys
import os

# Додаємо шлях до папки src, щоб можна було імпортувати lab4
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from lab4 import (
    find_substring,
    replace_substring,
    split_text,
    format_string_f,
    format_string_method,
    extract_emails,
    validate_phone_number,
    extract_hashtags,
    extract_mentions,
    count_words,
    count_sentences,
    word_frequency,
    # Додайте сюди інші функції, які хочете протестувати
)

class TestTextAnalyzer(unittest.TestCase):

    def test_find_substring(self):
        """Тест для функції find_substring."""
        self.assertEqual(find_substring("Hello, world!", "world"), 7)
        self.assertEqual(find_substring("NeoTerra 3000", "Python"), -1)

    def test_replace_substring(self):
        """Тест для функції replace_substring."""
        self.assertEqual(replace_substring("Hello, world!", "world", "Python"), "Hello, Python!")

    def test_split_text(self):
        """Тест для функції split_text."""
        self.assertEqual(split_text("Hello, world!", ", "), ["Hello", "world!"])

    def test_format_string_f(self):
        """Тест для функції format_string_f."""
        self.assertEqual(format_string_f("Alice", 30), "Мене звати Alice і мені 30 років.")

    def test_format_string_method(self):
        """Тест для функції format_string_method."""
        self.assertEqual(format_string_method("Bob", 25), "Мене звати Bob і мені 25 років.")

    def test_extract_emails(self):
        """Тест для функції extract_emails."""
        text = "Contact us at info@example.com or support@test.com"
        expected = ["info@example.com", "support@test.com"]
        self.assertEqual(extract_emails(text), expected)

    def test_validate_phone_number(self):
        """Тест для функції validate_phone_number."""
        self.assertTrue(validate_phone_number("+380123456789"))
        self.assertFalse(validate_phone_number("12345"))
        self.assertFalse(validate_phone_number("+38012"))

    def test_extract_hashtags(self):
        """Тест для функції extract_hashtags."""
        text = "I love #Python and #Programming"
        expected = ["#Python", "#Programming"]
        self.assertEqual(extract_hashtags(text), expected)

    def test_extract_mentions(self):
        """Тест для функції extract_mentions."""
        text = "Hello @user1 and @admin"
        expected = ["@user1", "@admin"]
        self.assertEqual(extract_mentions(text), expected)

    def test_count_words(self):
        """Тест для функції count_words."""
        text = "Один два три."
        self.assertEqual(count_words(text), 3)

    def test_count_sentences(self):
        """Тест для функції count_sentences."""
        text = "Привіт! Як справи? Все добре."
        self.assertEqual(count_sentences(text), 3)

    # === Тест 3 варіант ===

    def test_parse_csv(self):
        """Тест для парсингу CSV (Варіант 3)."""
        csv_text = "id,model,version\n1,NT-Net,v5.3\n2,QC-9000,v1.0"
        headers, data = parse_csv(csv_text)
        
        self.assertEqual(headers, ["id", "model", "version"])
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["model"], "NT-Net")

    def test_extract_network_versions(self):
        """Тест для витягу версій нейромережі (Варіант 3)."""
        text = "Наші нейромережі NT-Net v5.3 та QC-9000 v1.0 працюють."
        result = extract_network_versions(text)
        
        self.assertIn("NT-Net v5.3", result)
        self.assertIn("QC-9000 v1.0", result)


if __name__ == '__main__':
    # Запуск тестів
    unittest.main(verbosity=2)
