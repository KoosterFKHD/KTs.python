grades = [5, 4, 3, 5, 2, 4, 5, 3, 4]

print("Расшифровка оценок студента:")
for grade in grades:
    if grade == 5:
        print(f"Оценка {grade}: Отлично")
    elif grade == 4:
        print(f"Оценка {grade}: Хорошо")
    elif grade == 3:
        print(f"Оценка {grade}: Удовлетворительно")
    else:
        print(f"Оценка {grade}: Неудовлетворительно")

total_count = len(grades)
total_sum = sum(grades)
average_grade = round(total_sum / total_count, 2)
unsatisfactory_count = grades.count(2)

print(f"Общее количество оценок: {total_count}")
print(f"Сумма всех оценок: {total_sum}")
print(f"Среднее арифметическое: {average_grade}")
print(f"Количество оценок «Неудовлетворительно»: {unsatisfactory_count}")

index = 0
found_unsatisfactory = False

while index < len(grades):
    if grades[index] == 2:
        print(f"Первая оценка «Неудовлетворительно»: {grades[index]} (индекс {index})")
        found_unsatisfactory = True
        break
    index += 1

if not found_unsatisfactory:
    print("Оценок «Неудовлетворительно» нет.")

student = {
    "name": "Алексей",
    "age": 19,
    "grades": grades
}

print(f"Студент: {student['name']}, возраст: {student['age']}, средний балл: {average_grade}")

is_passed = average_grade >= 3
print(f"Студент сдал сессию: {is_passed}")