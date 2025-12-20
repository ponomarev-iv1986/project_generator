# Проект для тестирования {{ cookiecutter.project_slug }}

### Стек
* Язык программирования: **Python**

### Структура проекта
```
├── clients/                                                                    # Базовые клиенты
│   ├── http/                                                                   # HTTP клиенты
├── checkers/                                                                   # Проверки для конкретных методов
├── config/                                                                     # Конфигурационные файлы
├── data/                                                                       # Дополниельные тестовые данные
├── helpers/                                                                    # Классы-помощники
├── services/                                                                   # Сервисы и фасады
├── telegram_notifier/                                                          # Пакет-бот для отправки уведомлений
│   ├── bot.py                                                                  # Бот для уведомлений о результатах тестирования
├── tests/                                                                      # Тесты
│   ├── functional/                                                             # Функциональные тесты
│   ├── conftest.py                                                             # conftest с фикустурами
├── .gitignore                                                                  # .gitignore для игнорирования нежелательных файлов
├── .env                                                                        # Переменные окружения
├── .gitlab-ci.yml                                                              # Настройка пайплайна на gitlab
├── .pre-commit-config.yaml                                                     # Конфигурация pre-commit
├── Dockerfile                                                                  # Dockerfile для запуска тестов в контейнере
├── mypy.ini                                                                    # Конфигурация линтера mypy
├── telegram-notifier-config.ini                                                # Конфигурация бота для уведомлений    
├── pyproject.toml                                                              # Зависимости проекта
├── swagger-coverage-config-{{ cookiecutter.project_slug }}.json                # Конфигурация swagger-coverage для анализа тестового покрытия
└── README.md                                                                   # Описание проекта
```
