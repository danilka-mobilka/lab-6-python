def is_valid_IPv4_address(ip):
    """
    Функція для перевірки правильності введення адреси IPv4.
    
    Параметри:
    ip (str): Рядок, що містить адресу IPv4.
    
    Повертає:
    bool: True, якщо адреса IPv4 є правильною, і False в іншому випадку.
    """
    # Розділяємо рядок на частини за крапками
    parts = ip.split('.')
    
    # Перевіряємо, чи є рівно 4 частини
    if len(parts) != 4:
        return False
    
    # Перевіряємо кожну частину
    for part in parts:
        # Перевіряємо, чи частина є числом
        if not part.isdigit():
            return False
        
        # Перевіряємо, чи число в діапазоні 0-255
        num = int(part)
        if num < 0 or num > 255:
            return False
        
        # Перевіряємо на ведучі нулі (крім самого нуля)
        if len(part) > 1 and part[0] == '0':
            return False
    
    return True

# Тести
print(is_valid_IPv4_address('192.168.0.1'))     # Очікуваний результат: True
print(is_valid_IPv4_address('256.0.0.1'))       # Очікуваний результат: False
print(is_valid_IPv4_address('192.168.0.abc'))   # Очікуваний результат: False