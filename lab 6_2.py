def sum_positive_numbers(numbers):
    # Ініціалізуємо змінну для суми
    total = 0
    
    # Проходимо по всіх числах у списку
    for num in numbers:
        # Перевіряємо, чи число додатне
        if num > 0:
            total += num  # Додаємо до суми
    
    return total

# Тестування функції
test_data = [
    [1, -2, 3, -4, 5],
    [-1, -2, -3, -4, -5],
    [0, 0, 0, 0, 0],
    [10, 20, 30, 40, 50]
]

test_results = [9, 0, 0, 150]

for i in range(len(test_data)):
    result = sum_positive_numbers(test_data[i])
    if result == test_results[i]:
        print("OK")
    else:
        print("Failed")