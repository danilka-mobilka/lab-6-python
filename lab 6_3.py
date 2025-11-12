def filter_even_numbers(input_list):
    # Створюємо порожній список для парних чисел
    even_numbers = []
    
    # Проходимо по всіх елементах вхідного списку
    for number in input_list:
        # Перевіряємо, чи число парне
        if number % 2 == 0:
            even_numbers.append(number)
    
    return even_numbers

# Тестовий код для перевірки роботи функції
test_cases = [
    ([1, 2, 3, 4, 5], [2, 4]),
    ([11, 13, 17, 19], []),
    ([2, 4, 6, 8], [2, 4, 6, 8]),
    ([], []),
]

for input_list, expected_output in test_cases:
    result = filter_even_numbers(input_list)
    if result == expected_output:
        print(f"Test passed: {input_list} -> {expected_output}")
    else:
        print(f"Test failed: {input_list} -> {result}, expected: {expected_output}")