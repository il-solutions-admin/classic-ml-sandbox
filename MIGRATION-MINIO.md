# 🔄 Миграция с YandexCloud на MinIO

## 📋 Что изменилось

### ✅ Добавлено
- **MinIO сервис** - локальное S3-совместимое хранилище
- **Локальное хранение** - все данные теперь хранятся локально
- **Автоматическая инициализация** - скрипт `init-minio.py` создает структуру

### 🔄 Изменено
- **MLflow** - теперь использует MinIO вместо YandexCloud
- **Jupyter** - настроен для работы с MinIO
- **Переменные окружения** - обновлены для MinIO

### ❌ Убрано
- **YandexCloud зависимости** - больше не нужны внешние ключи
- **AWS_ACCESS_KEY_ID** - заменен на MINIO_ROOT_USER
- **AWS_SECRET_ACCESS_KEY** - заменен на MINIO_ROOT_PASSWORD

## 🚀 Пошаговая миграция

### 1. Остановите текущий проект
```bash
docker-compose down
```

### 2. Обновите файл .env
```bash
# Удалите старые переменные YandexCloud
# AWS_ACCESS_KEY_ID=your_yandex_key
# AWS_SECRET_ACCESS_KEY=your_yandex_secret

# Добавьте новые переменные MinIO
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin
```

### 3. Запустите проект с MinIO
```bash
docker-compose up -d
```

### 4. Дождитесь запуска MinIO
```bash
docker-compose logs -f minio
```

### 5. Инициализируйте MinIO
```bash
# Установите зависимости
pip install -r requirements.txt

# Инициализируйте MinIO
python init-minio.py
```

### 6. Проверьте работу
```bash
# Проверьте подключение
python test-minio.py

# Откройте MinIO консоль: http://localhost:9001
# Логин: minioadmin / minioadmin
```

## 🔧 Конфигурация MinIO

### Переменные окружения
```bash
# MinIO Configuration
MINIO_ROOT_USER=minioadmin          # Логин администратора
MINIO_ROOT_PASSWORD=minioadmin      # Пароль администратора

# AWS S3 совместимость
AWS_ENDPOINT_URL=http://localhost:9000
AWS_ACCESS_KEY_ID=minioadmin
AWS_SECRET_ACCESS_KEY=minioadmin
AWS_DEFAULT_REGION=us-east-1
AWS_S3_FORCE_PATH_STYLE=true
```

### Структура bucket'а
```
mlops-check/
├── mlflow/              # Артефакты MLflow
│   ├── artifacts/       # Модели и артефакты
│   └── models/          # Сохраненные модели
├── data/                # Данные для обучения
│   ├── raw/             # Сырые данные
│   ├── processed/       # Обработанные данные
│   └── models/          # Данные моделей
├── logs/                # Логи выполнения
└── temp/                # Временные файлы
```

## 📊 Проверка миграции

### 1. MinIO доступен
- ✅ http://localhost:9001 - веб-консоль
- ✅ http://localhost:9000 - API endpoint

### 2. MLflow работает с MinIO
- ✅ http://localhost:5050 - MLflow UI
- ✅ Модели сохраняются в MinIO

### 3. Jupyter работает с MinIO
- ✅ http://localhost:8888 - Jupyter
- ✅ Подключение к MinIO через boto3

### 4. Airflow работает
- ✅ http://localhost:8080 - Airflow UI
- ✅ DAG'и выполняются корректно

## 🆘 Устранение проблем

### MinIO не запускается
```bash
# Проверьте логи
docker-compose logs minio

# Проверьте порты
netstat -an | grep 9000
netstat -an | grep 9001

# Перезапустите MinIO
docker-compose restart minio
```

### MLflow не подключается к MinIO
```bash
# Проверьте переменные окружения
docker-compose exec mlflow-service env | grep AWS

# Проверьте сеть
docker network inspect aflow_default

# Перезапустите MLflow
docker-compose restart mlflow-service
```

### Bucket не создается
```bash
# Запустите инициализацию вручную
python init-minio.py

# Проверьте права доступа
docker-compose exec minio ls -la /data
```

## 📈 Преимущества MinIO

### ✅ Локальное хранение
- **Быстрый доступ** - нет задержек сети
- **Безопасность** - данные не покидают ваш компьютер
- **Контроль** - полный контроль над данными

### ✅ S3 совместимость
- **Стандартный API** - используйте boto3, s3fs
- **Легкая миграция** - простой переход на облачные S3
- **Совместимость** - работает с любыми S3-совместимыми инструментами

### ✅ Простота использования
- **Автоматическая инициализация** - один скрипт
- **Веб-интерфейс** - удобное управление файлами
- **Мониторинг** - встроенные метрики

## 🔮 Следующие шаги

### 1. Перенесите данные
```python
# Скопируйте данные из YandexCloud в MinIO
import boto3

# Старый клиент (YandexCloud)
old_s3 = boto3.client('s3', 
    endpoint_url='https://storage.yandexcloud.net',
    aws_access_key_id='your_old_key',
    aws_secret_access_key='your_old_secret'
)

# Новый клиент (MinIO)
new_s3 = boto3.client('s3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='minioadmin',
    aws_secret_access_key='minioadmin'
)

# Копирование данных
# ... ваш код миграции
```

### 2. Обновите скрипты
- Замените `https://storage.yandexcloud.net` на `http://localhost:9000`
- Обновите ключи доступа
- Добавьте `AWS_S3_FORCE_PATH_STYLE=true`

### 3. Настройте мониторинг
- Добавьте алерты на MinIO
- Настройте логирование
- Создайте дашборды

## 🎯 Результат миграции

После успешной миграции у вас будет:

- 🚀 **Полностью локальная** MLOps инфраструктура
- 💾 **S3-совместимое хранилище** для всех данных
- 🔒 **Безопасное хранение** без внешних зависимостей
- 📊 **Полный контроль** над данными и метаданными
- 🎉 **Готовая к продакшену** архитектура

---

**🎉 Поздравляем! Миграция на MinIO завершена успешно!**
