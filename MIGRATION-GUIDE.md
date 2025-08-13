# Руководство по миграции с YandexCloud на MinIO

## Обзор изменений

Проект был успешно мигрирован с YandexCloud на MinIO для локального S3-совместимого хранилища.

## Что изменилось

### 1. Docker Compose конфигурация
- ✅ Добавлен сервис MinIO
- ✅ Обновлена конфигурация MLflow для использования MinIO
- ✅ Обновлена конфигурация Jupyter для использования MinIO
- ✅ Добавлены зависимости между сервисами

### 2. Переменные окружения
**Было (YandexCloud):**
```bash
AWS_ENDPOINT_URL=https://storage.yandexcloud.net
AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID}
AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY}
AWS_DEFAULT_REGION=ru-central1
```

**Стало (MinIO):**
```bash
AWS_ENDPOINT_URL=http://minio:9000
AWS_ACCESS_KEY_ID=minioadmin
AWS_SECRET_ACCESS_KEY=minioadmin
AWS_DEFAULT_REGION=us-east-1
AWS_S3_FORCE_PATH_STYLE=true
```

### 3. Новые сервисы
- **MinIO**: http://localhost:9000 (API), http://localhost:9001 (Console)
- **Данные**: Сохраняются локально в Docker volume `minio-data`

## Пошаговая миграция

### Шаг 1: Остановка проекта
```bash
docker-compose down
```

### Шаг 2: Запуск с MinIO
```bash
# Для Linux/Mac
./start-project.sh

# Для Windows
.\start-project.ps1

# Или вручную
docker-compose up -d
```

### Шаг 3: Инициализация MinIO
```bash
python init-minio.py
```

### Шаг 4: Проверка работы
```bash
python test-minio.py
```

## Преимущества MinIO

1. **Локальное развертывание** - не требует внешних сервисов
2. **S3-совместимость** - полная совместимость с AWS S3 API
3. **Простота настройки** - готов к использованию из коробки
4. **Бесплатность** - открытый исходный код
5. **Производительность** - оптимизирован для высоких нагрузок

## Проверка миграции

### 1. MinIO Console
- Откройте http://localhost:9001
- Войдите с `minioadmin` / `minioadmin`
- Проверьте bucket `mlops-check`

### 2. MLflow
- Откройте http://localhost:5050
- Проверьте, что artifact store работает с MinIO

### 3. Jupyter
- Откройте http://localhost:8888
- Проверьте подключение к MinIO через boto3

### 4. Airflow
- Откройте http://localhost:8080
- Проверьте, что все DAG'и работают

## Устранение неполадок

### Проблема: MinIO не запускается
```bash
# Проверьте логи
docker-compose logs minio

# Перезапустите сервис
docker-compose restart minio
```

### Проблема: MLflow не может подключиться к MinIO
```bash
# Проверьте, что MinIO запущен
docker-compose ps minio

# Проверьте bucket
python init-minio.py
```

### Проблема: Jupyter не может подключиться к MinIO
```bash
# Проверьте переменные окружения
docker-compose exec jupyter env | grep AWS

# Перезапустите Jupyter
docker-compose restart jupyter
```

## Откат к YandexCloud

Если нужно вернуться к YandexCloud:

1. Восстановите старую версию `docker-compose.yml`
2. Создайте файл `.env` с переменными YandexCloud
3. Перезапустите проект

## Поддержка

При возникновении проблем:
1. Проверьте логи: `docker-compose logs [service-name]`
2. Запустите диагностику: `python test-minio.py`
3. Проверьте статус сервисов: `docker-compose ps`
