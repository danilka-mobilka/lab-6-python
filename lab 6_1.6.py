# Приклад 1.6. Функція оцінювання індексу маси тіла (ІМТ)

# Базова версія функції
def bmi(weight, height):
    return weight / height ** 2

print("Базова версія:")
print(bmi(52.5, 1.65))  # 19.283746556473833

# Модифікована версія з перевіркою параметрів
def bmi(weight, height):
    if height < 1.0 or height > 2.5 or \
       weight < 20 or weight > 200:
        return None
    return weight / height ** 2

print("\nМодифікована версія з перевірками:")
print(bmi(52.5, 1.65))   # Коректні дані
print(bmi(352.5, 1.65))  # Некоректна вага
print(bmi(52.5, 0.5))    # Некоректний зріст