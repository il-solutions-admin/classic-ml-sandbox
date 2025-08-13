# Настройка MinIO для проекта

## Описание
Проект теперь использует MinIO вместо YandexCloud для S3-совместимого хранилища.

## Конфигурация MinIO

### Доступ к MinIO
- **API Endpoint**: http://localhost:9000
- **Web Console**: http://localhost:9001
- **Username**: minioadmin
- **Password**: minioadmin

### Переменные окружения
Создайте файл `.env` в корне проекта со следующим содержимым:

```bash
# MinIO Configuration
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin

# Airflow Configuration
AIRFLOW_UID=50000
AIRFLOW_PROJ_DIR=.

# MLflow Configuration
MLFLOW_TRACKING_URI=http://localhost:5050
```

## Запуск проекта

1. Запустите все сервисы:
```bash
docker-compose up -d
```

2. Откройте MinIO Console: http://localhost:9001
3. Войдите с учетными данными: minioadmin / minioadmin
4. Создайте bucket `mlops-check` для MLflow

## Сервисы, использующие MinIO

### MLflow
- **Endpoint**: http://localhost:5050
- **Artifact Store**: s3://mlops-check/mlflow
- **S3 Endpoint**: http://minio:9000

### Jupyter
- **Endpoint**: http://localhost:8888
- **MLflow Tracking**: http://mlflow-service:5000
- **S3 Endpoint**: http://minio:9000

### Airflow
- **Web UI**: http://localhost:8080
- **Username**: airflow
- **Password**: airflow

## Преимущества MinIO

1. **Локальное развертывание** - не требует внешних сервисов
2. **S3-совместимость** - полная совместимость с AWS S3 API
3. **Простота настройки** - готов к использованию из коробки
4. **Бесплатность** - открытый исходный код
5. **Производительность** - оптимизирован для высоких нагрузок

## Миграция с YandexCloud

Все сервисы автоматически настроены для работы с MinIO:
- MLflow использует MinIO как artifact store
- Jupyter настроен для работы с MinIO через boto3
- Airflow может использовать MinIO для хранения данных
