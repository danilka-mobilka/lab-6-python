def is_palindrome(word):
    """
    Функція, яка перевіряє, чи є слово паліндромом.
    
    Параметри:
    word (str): Рядок для перевірки.
    
    Повертає:
    bool: True, якщо слово є паліндромом, і False в іншому випадку.
    """
    # Перетворюємо слово у нижній регістр для порівняння
    word = word.lower()
    
    # Порівнюємо слово з його реверсом
    return word == word[::-1]

# Тести
print(is_palindrome("radar"))  # Очікуваний результат: True
print(is_palindrome("hello"))  # Очікуваний результат: False
print(is_palindrome("level"))  # Очікуваний результат: True