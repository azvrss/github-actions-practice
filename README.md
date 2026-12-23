# Практика Git и GitHub Actions

**Студент:** Каталевич Тимофей Юрьевич  
**Группа:** ИБ-23-1  
**Проект:** консольный калькулятор с автотестами

## Запуск калькулятора

Требуется Python 3.10 или новее.

```bash
python calculator.py 8 4 add
python calculator.py 8 4 subtract
python calculator.py 8 4 multiply
python calculator.py 8 4 divide
```

## Запуск тестов

python -m unittest discover -s tests -v

## Автоматизация

GitHub Actions запускает автотесты при создании или обновлении Pull Request в main, а также при отправке изменений в main.
