# 🚀 MLOps Sandbox

Полнофункциональная MLOps песочница для разработки, тестирования и развертывания машинного обучения с использованием современных инструментов и технологий.

## 🏗️ Архитектура

### Сервисы

| Сервис | Описание | URL | Логин/Пароль |
|--------|----------|-----|---------------|
| **MinIO** | S3-совместимое локальное хранилище | http://localhost:9001 | `minioadmin` / `minioadmin` |
| **MLflow** | Управление ML жизненным циклом | http://localhost:5050 | - |
| **Jupyter** | Интерактивная разработка | http://localhost:8888 | - |
| **Airflow** | Оркестрация рабочих процессов | http://localhost:8080 | `airflow` / `airflow` |
| **Hadoop** | Распределенное хранение | http://localhost:9870 | - |

### MinIO - Локальное S3 хранилище

- **API Endpoint**: `http://localhost:9000`
- **Web Console**: `http://localhost:9001`
- **Bucket**: `mlops-check`
- **Структура папок**:
  - `mlflow/` - артефакты MLflow
  - `data/` - данные для обучения
  - `models/` - обученные модели
  - `logs/` - логи выполнения

## 🚀 Быстрый старт

### Предварительные требования

- Docker и Docker Compose
- Python 3.8+
- Git

### Запуск проекта

#### Windows (PowerShell)
```powershell
# Клонируйте репозиторий
git clone <your-repo-url>
cd aflow

# Создайте .env файл
copy env.example .env

# Запустите проект
.\start-project.ps1
```

#### Linux/Mac
```bash
# Клонируйте репозиторий
git clone <your-repo-url>
cd aflow

# Создайте .env файл
cp env.example .env

# Запустите проект
./start-project.sh
```

#### Ручной запуск
```bash
# Создайте .env файл
cp env.example .env

# Запустите все сервисы
docker-compose up -d

# Дождитесь запуска MinIO
docker-compose logs -f minio
```

### Инициализация MinIO

После запуска всех сервисов инициализируйте MinIO:

```bash
# Установите зависимости
pip install -r requirements.txt

# Инициализируйте MinIO
python init-minio.py

# Проверьте подключение
python test-minio.py
```

## 📁 Структура проекта

```
aflow/
├── dags/                    # Airflow DAG'и
├── data/                    # Данные для обучения
├── jupyter-data/           # Jupyter notebooks
├── logs/                   # Логи Airflow
├── plugins/                # Плагины Airflow
├── config/                 # Конфигурация
├── docker-compose.yml      # Docker Compose конфигурация
├── Dockerfile              # Образ для Airflow
├── Dockerfile.jupyter      # Образ для Jupyter
├── requirements.txt        # Python зависимости
├── init-minio.py          # Инициализация MinIO
├── test-minio.py          # Тестирование MinIO
└── README.md              # Документация
```

## 🔧 Конфигурация

### Переменные окружения (.env)

```bash
# MinIO Configuration
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin

# Airflow Configuration
AIRFLOW_UID=50000
AIRFLOW_PROJ_DIR=.
_AIRFLOW_WWW_USER_USERNAME=airflow
_AIRFLOW_WWW_USER_PASSWORD=airflow

# MLflow Configuration
MLFLOW_TRACKING_URI=http://localhost:5050
```

### Портфолио

| Сервис | Внешний порт | Внутренний порт |
|--------|--------------|-----------------|
| MinIO API | 9000 | 9000 |
| MinIO Console | 9001 | 9001 |
| MLflow | 5050 | 5000 |
| Jupyter | 8888 | 8888 |
| Airflow | 8080 | 8080 |
| Hadoop NameNode | 9870 | 9870 |
| Hadoop DataNode | 9864 | 9864 |

## 💻 Использование

### 1. Исследование данных (Jupyter + MinIO)

```python
import boto3
import pandas as pd

# Подключение к MinIO
s3_client = boto3.client(
    's3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='minioadmin',
    aws_secret_access_key='minioadmin',
    region_name='us-east-1'
)

# Загрузка данных
s3_client.upload_file('data/train.csv', 'mlops-check', 'data/raw/train.csv')

# Чтение данных
response = s3_client.get_object(Bucket='mlops-check', Key='data/raw/train.csv')
df = pd.read_csv(response['Body'])
```

### 2. MLflow эксперименты

```python
import mlflow
import mlflow.sklearn

# Настройка MLflow
mlflow.set_tracking_uri("http://localhost:5050")
mlflow.set_experiment("my-experiment")

# Логирование параметров и метрик
with mlflow.start_run():
    mlflow.log_param("alpha", 0.1)
    mlflow.log_metric("rmse", 0.5)
    
    # Сохранение модели в MinIO
    mlflow.sklearn.log_model(model, "model")
```

### 3. Airflow автоматизация

```python
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime

def train_model():
    # Ваш код обучения модели
    pass

dag = DAG('ml_pipeline', start_date=datetime(2024, 1, 1))

train_task = PythonOperator(
    task_id='train_model',
    python_callable=train_model,
    dag=dag
)
```

### 4. PySpark + Hadoop

```python
from pyspark.sql import SparkSession

# Создание Spark сессии
spark = SparkSession.builder \
    .appName("MLOps") \
    .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:8020") \
    .getOrCreate()

# Чтение данных из HDFS
df = spark.read.csv("hdfs://localhost:8020/jupyter-share/data.csv")
```

## 📊 Мониторинг и логи

### Просмотр логов

```bash
# Логи конкретного сервиса
docker-compose logs -f [service-name]

# Логи всех сервисов
docker-compose logs -f

# Логи с временными метками
docker-compose logs -f --timestamps
```

### Проверка статуса

```bash
# Статус всех сервисов
docker-compose ps

# Использование ресурсов
docker stats

# Проверка здоровья
docker-compose ps --format "table {{.Name}}\t{{.Status}}\t{{.Ports}}"
```

## 🛠️ Полезные команды

### Docker Compose

```bash
# Запуск
docker-compose up -d

# Остановка
docker-compose down

# Перезапуск
docker-compose restart

# Пересборка
docker-compose build --no-cache

# Очистка
docker-compose down --volumes --remove-orphans
```

### Управление сервисами

```bash
# Запуск конкретного сервиса
docker-compose up -d [service-name]

# Остановка конкретного сервиса
docker-compose stop [service-name]

# Логи конкретного сервиса
docker-compose logs [service-name]
```

## 🔄 Обновление

```bash
# Остановите проект
docker-compose down

# Обновите код
git pull origin main

# Пересоберите образы
docker-compose build --no-cache

# Запустите заново
docker-compose up -d
```

## 🆘 Устранение неполадок

### Частые проблемы

1. **MinIO не запускается**
   - Проверьте порты 9000 и 9001
   - Убедитесь, что Docker имеет достаточно памяти

2. **MLflow не подключается к MinIO**
   - Проверьте переменные окружения
   - Убедитесь, что MinIO запущен

3. **Airflow не стартует**
   - Проверьте права доступа к папкам
   - Убедитесь, что PostgreSQL запущен

4. **Jupyter kernel errors**
   - Перезапустите Jupyter контейнер
   - Создайте новый notebook

### Полезные команды диагностики

```bash
# Проверка сетевых соединений
docker network ls
docker network inspect aflow_default

# Проверка volumes
docker volume ls
docker volume inspect aflow_minio-data

# Проверка образов
docker images | grep aflow
```


