def is_prime(num):
    """
    Функція для перевірки, чи є число простим.
    
    Параметри:
    num (int): Число для перевірки.
    
    Повертає:
    bool: True, якщо число є простим, False - в іншому випадку.
    """
    # Числа менші за 2 не є простими
    if num < 2:
        return False
    
    # Перевіряємо дільники від 2 до квадратного кореня з num
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    
    return True

# Тестування функції is_prime
for i in range(1, 20):
    if is_prime(i):
        print(i, end=" ")
print()