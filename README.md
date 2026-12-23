# Практика Git и GitHub Actions

**Студент:** Каталевич Тимофей Юрьевич 
**Группа:** ИБ-23-1
**Проект:** консольный калькулятор с автотестами

Небольшой независимый учебный проект для задания по GitHub. Он не связан с лабораторной Flask + Redis.

## Запуск

Требуется Python 3.10 или новее:

```bash
python calculator.py 8 4 add
python calculator.py 8 4 subtract
python calculator.py 8 4 multiply
python calculator.py 8 4 divide
```

## Локальный запуск тестов

```bash
python -m unittest discover -s tests -v
```

GitHub Actions запускает этот тестовый набор для Pull Request в `main` и при push в `main`.

## Отправка задания

Создайте на GitHub пустой репозиторий, затем в этой папке выполните `git init -b main`. Сделайте отдельную ветку `feature/automation`, три содержательных коммита, отправьте обе ветки на GitHub, откройте Pull Request в `main`, дождитесь зелёного результата Actions и выполните Merge.
