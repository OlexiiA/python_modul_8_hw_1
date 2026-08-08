# Python Module 8 — Homework

# Завдання 1 — Fibonacci + cache

## Що треба зробити

Створити функцію:

```python
caching_fibonacci()
```

Вона повинна повернути іншу функцію:

```python
fibonacci(n)
```

`fibonacci(n)` рахує число Фібоначчі.

Послідовність виглядає так:

```text
0, 1, 1, 2, 3, 5, 8, 13...
```

Кожне нове число — це сума двох попередніх.

Наприклад:

```text
3 + 5 = 8
5 + 8 = 13
```

---

## Що таке рекурсія

Рекурсія — це коли функція викликає сама себе.

У Fibonacci:

```python
fibonacci(n - 1) + fibonacci(n - 2)
```

Наприклад:

```python
fibonacci(5)
```

буде використовувати:

```python
fibonacci(4) + fibonacci(3)
```

---

## Що таке cache

```python
cache = {}
```

Це звичайний словник.

У ньому ми зберігаємо вже знайдені результати.

Наприклад:

```python
cache[5] = 5
cache[6] = 8
```

Якщо число вже є у `cache`, повторно його рахувати не потрібно.

```python
if n in cache:
    return cache[n]
```

---

## Головна логіка

```python
def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0

        if n == 1:
            return 1

        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        return cache[n]

    return fibonacci
```

Зверни увагу:

```python
return fibonacci
```

Тут ми **не запускаємо** `fibonacci`.

Ми повертаємо саму функцію.

Тому далі пишемо:

```python
fib = caching_fibonacci()
```

Тепер `fib` — це наша функція `fibonacci`.

---

## Як перевірити

```python
fib = caching_fibonacci()

print(fib(10))
print(fib(15))
```

Очікуємо:

```text
55
610
```

---

# Завдання 2 — generator_numbers

## Що треба зробити

Є текст:

```text
дохід 1000.01 додатково 27.45 і 324.00
```

Потрібно:

1. знайти числа;
2. перетворити їх у `float`;
3. віддавати числа по одному через `yield`;
4. порахувати їх суму.

---

## Пошук чисел

Для цього використовується модуль:

```python
import re
```

Пошук:

```python
re.findall(r"\d+\.\d+", text)
```

Наприклад результат:

```python
["1000.01", "27.45", "324.00"]
```

Важливо: поки що це рядки `str`.

Тому робимо:

```python
float(number)
```

---

## Що робить yield

```python
yield float(number)
```

`yield` не повертає всі числа одразу.

Він віддає:

```text
1000.01
```

потім:

```text
27.45
```

потім:

```text
324.00
```

Тобто генератор віддає значення **по одному**.

---

## generator_numbers

```python
def generator_numbers(text):
    numbers = re.findall(r"\d+\.\d+", text)

    for number in numbers:
        yield float(number)
```

---

## sum_profit

Друга функція отримує текст і функцію-генератор:

```python
def sum_profit(text, func):
    total = 0

    for number in func(text):
        total += number

    return total
```

Тут:

```python
func(text)
```

це фактично:

```python
generator_numbers(text)
```

---

## Як перевірити

```python
text = (
    "Загальний дохід працівника складається з декількох частин: "
    "1000.01 як основний дохід, доповнений додатковими "
    "надходженнями 27.45 і 324.00 доларів."
)

total_income = sum_profit(text, generator_numbers)

print(f"Загальний дохід: {total_income}")
```

Очікуємо:

```text
Загальний дохід: 1351.46
```

---

# Завдання 3 — аналіз лог-файлу

> Завдання добре тренує роботу з файлами.

## Що таке log

Лог — це файл із записами про роботу програми.

Наприклад:

```text
2024-01-22 08:30:01 INFO User logged in successfully.
2024-01-22 09:00:45 ERROR Database connection failed.
```

Тут є:

```text
дата
час
рівень
повідомлення
```

---

## Що треба зробити

Програма повинна:

1. прочитати `logs.txt`;
2. розібрати кожен рядок;
3. порахувати `INFO`, `DEBUG`, `ERROR`, `WARNING`;
4. показати таблицю;
5. за бажанням показати тільки певний рівень, наприклад `ERROR`.

---

## 1. parse_log_line

Функція отримує один рядок:

```python
2024-01-22 08:30:01 INFO User logged in successfully.
```

Розділяємо його:

```python
parts = line.strip().split(maxsplit=3)
```

Отримаємо:

```python
[
    "2024-01-22",
    "08:30:01",
    "INFO",
    "User logged in successfully."
]
```

Потім створюємо словник:

```python
{
    "date": parts[0],
    "time": parts[1],
    "level": parts[2],
    "message": parts[3]
}
```

---

## 2. load_logs

Ця функція відкриває файл:

```python
with open(file_path, "r", encoding="utf-8") as file:
```

І читає його рядок за рядком:

```python
for line in file:
```

Кожен рядок передаємо у:

```python
parse_log_line(line)
```

Результати додаємо у список.

---

## 3. filter_logs_by_level

Ця функція залишає тільки потрібний рівень.

Наприклад:

```text
ERROR
```

Ми використали:

```python
filter()
```

і:

```python
lambda
```

Приклад:

```python
result = filter(
    lambda log: log["level"].lower() == level.lower(),
    logs
)
```

Потім:

```python
return list(result)
```

---

## 4. count_logs_by_level

Створюємо словник:

```python
counts = {}
```

І рахуємо рівні:

```python
if level in counts:
    counts[level] += 1
else:
    counts[level] = 1
```

Наприклад результат:

```python
{
    "INFO": 4,
    "DEBUG": 3,
    "ERROR": 2,
    "WARNING": 1
}
```

---

## 5. display_log_counts

Ця функція просто красиво друкує результат:

```text
Рівень логування | Кількість
-----------------|----------
INFO             | 4
DEBUG            | 3
ERROR            | 2
WARNING          | 1
```

---

## Що таке sys.argv

У цьому завданні файл передається через термінал.

Для цього:

```python
import sys
```

`sys.argv` містить те, що ми написали після команди `python`.

Наприклад:

```bash
python main.py logs.txt
```

Тоді:

```python
sys.argv[0]
```

це:

```text
main.py
```

а:

```python
sys.argv[1]
```

це:

```text
logs.txt
```

Тому:

```python
file_path = sys.argv[1]
```

отримує шлях до файлу.

---

## Як запустити завдання 3

Спочатку перейти у папку:

```bash
cd "python_modul_8_hw_1/Task_3"
```

Потім:

```bash
python main.py logs.txt
```

Очікуємо приблизно:

```text
Рівень логування | Кількість
-----------------|----------
INFO             | 4
DEBUG            | 3
ERROR            | 2
WARNING          | 1
```

---

## Як показати тільки ERROR

```bash
python main.py logs.txt error
```

Тоді програма покаже загальну статистику і окремо записи `ERROR`.

---

## Навіщо try / except

Якщо файлу немає:

```python
except FileNotFoundError:
    print("File not found.")
```

Програма не падає, а показує зрозуміле повідомлення.

---

# Завдання 4 — бот + decorator

## Що треба зробити

Ми беремо бота з попереднього домашнього завдання.

У нього є команди:

```text
hello
add
change
phone
all
close
exit
```

Тепер потрібно зробити так, щоб неправильне введення користувача **не ламало програму**.

Для цього використовується декоратор:

```python
input_error
```

---

## Що таке декоратор простими словами

Декоратор — це функція, яка обгортає іншу функцію і додає їй додаткову поведінку.

У нашому випадку:

```text
функція бота
     ↓
input_error
     ↓
перевірка помилок
```

---

## Декоратор input_error

```python
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError:
            return "Give me name and phone please."

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Enter user name."

    return inner
```

---

## Що таке try / except

У `try` запускаємо код:

```python
try:
    return func(*args, **kwargs)
```

Якщо виникла помилка, Python переходить у відповідний `except`.

Наприклад:

```python
except ValueError:
```

---

## ValueError

Наприклад функція очікує:

```python
name, phone = args
```

А користувач написав:

```text
add Bob
```

У `args` тільки:

```python
["Bob"]
```

А Python очікує два значення:

```text
name
phone
```

Тому виникає:

```text
ValueError
```

Декоратор поверне:

```text
Give me name and phone please.
```

---

## IndexError

Наприклад:

```python
name = args[0]
```

А користувач написав:

```text
phone
```

`args` буде:

```python
[]
```

Елемента:

```python
args[0]
```

немає.

Тому виникає:

```text
IndexError
```

---

## KeyError

Наприклад ми шукаємо контакт:

```python
phone = contacts[name]
```

А такого імені немає у словнику.

Виникає:

```text
KeyError
```

---

## Як додати декоратор до функції

Просто ставимо:

```python
@input_error
```

над функцією:

```python
@input_error
def add_contact(args, contacts):
    ...
```

Так само можна обгорнути:

```python
@input_error
def change_contact(...):
    ...

@input_error
def show_phone(...):
    ...
```

---

## Приклад перевірки бота

Запускаємо:

```bash
python task_4.py
```

Нормальна команда:

```text
add Bob 0501234567
```

Очікуємо:

```text
Contact added.
```

Помилка:

```text
add Bob
```

Очікуємо повідомлення про неправильні аргументи, але програма продовжує працювати.

---

# Головне з цього ДЗ

### Завдання 1

```text
closure + recursion + dictionary cache
```

- внутрішня функція може пам'ятати `cache`;
- рекурсія — функція викликає сама себе;
- кеш не дозволяє рахувати те саме багато разів.

### Завдання 2

```text
regex + generator + yield
```

- `re.findall()` знаходить числа;
- `yield` віддає значення по одному;
- інша функція може перебирати генератор циклом `for`.

### Завдання 3

```text
files + dictionaries + filter + lambda + sys.argv
```

- читаємо файл;
- перетворюємо рядки у словники;
- рахуємо рівні логів;
- отримуємо аргументи з терміналу.

### Завдання 4

```text
decorator + try / except
```

- декоратор обгортає функції;
- `try` запускає код;
- `except` ловить помилки;
- бот не завершує роботу через неправильне введення.

---

# Коротка шпаргалка

```python
# Словник
data = {}

# Перевірка ключа
if key in data:
    ...

# Генератор
yield value

# Регулярний вираз
re.findall(pattern, text)

# Відкрити файл
with open(file_path, "r", encoding="utf-8") as file:
    ...

# Аргументи терміналу
sys.argv

# Обробка помилок
try:
    ...
except ValueError:
    ...

# Декоратор
@input_error
def function():
    ...
```

---

## Підсумок

У цьому домашньому завданні я попрактикував:

```text
замикання
рекурсію
кешування
генератори
yield
регулярні вирази
роботу з файлами
словники
filter
lambda
sys.argv
try / except
декоратори
```
