# 🚀 MLOps Песочница

Полнофункциональная среда для экспериментов с MLOps, включающая все необходимые инструменты для разработки, обучения и развертывания моделей машинного обучения.

## 🎯 Что это такое?

Это локальная песочница, которая эмулирует производственную MLOps инфраструктуру на вашем компьютере. Вместо использования облачных сервисов, все компоненты работают локально через Docker.

## 🛠️ Что включено

| Сервис | Описание | URL | Логин |
|--------|----------|-----|-------|
| **MinIO** | S3-совместимое хранилище для данных и артефактов | API: http://localhost:9000<br>Console: http://localhost:9001 | `minioadmin` / `minioadmin` |
| **MLflow** | Отслеживание экспериментов и управление моделями | http://localhost:5050 | - |
| **Jupyter** | Интерактивная разработка и обучение моделей | http://localhost:8888 | - |
| **Airflow** | Планировщик задач и оркестрация пайплайнов | http://localhost:8080 | `airflow` / `airflow` |
| **Hadoop** | Распределенное хранение и обработка данных | NameNode: http://localhost:9870 | - |

## 🚀 Быстрый старт

### Предварительные требования

- **Docker Desktop** (для Windows/Mac) или **Docker + Docker Compose** (для Linux)
- **Python 3.8+** с pip
- **Git** для клонирования репозитория

### Шаг 1: Клонирование и запуск

```bash
# Клонируйте репозиторий
git clone <your-repo-url>
cd aflow

# Запустите проект (выберите команду для вашей ОС)
# Для Windows:
.\start-project.ps1

# Для Linux/Mac:
./start-project.sh

# Или вручную:
docker-compose up -d
```

### Шаг 2: Инициализация MinIO

```bash
# Установите зависимости
pip install -r requirements.txt

# Инициализируйте MinIO bucket
python init-minio.py
```

### Шаг 3: Проверка работы

```bash
# Проверьте подключение ко всем сервисам
python test-minio.py
```

## 📚 Как использовать

### 🔍 Исследование данных

1. **Откройте Jupyter**: http://localhost:8888
2. **Создайте новую тетрадку** или откройте существующую из папки `dags/`
3. **Подключитесь к MinIO** для загрузки данных:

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
response = s3_client.get_object(Bucket='mlops-check', Key='data/your_dataset.csv')
df = pd.read_csv(response['Body'])
```

### 🧪 Эксперименты с MLflow

1. **Откройте MLflow**: http://localhost:5050
2. **В Jupyter создайте эксперимент**:

```python
import mlflow

# Настройка MLflow
mlflow.set_tracking_uri("http://localhost:5050")
mlflow.set_experiment("my_experiment")

# Логирование параметров и метрик
with mlflow.start_run():
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_param("epochs", 100)
    
    # Ваш код обучения модели
    # ...
    
    mlflow.log_metric("accuracy", 0.95)
    mlflow.log_metric("loss", 0.12)
    
    # Сохранение модели
    mlflow.sklearn.log_model(model, "model")
```

### 🔄 Автоматизация с Airflow

1. **Откройте Airflow**: http://localhost:8080
2. **Создайте DAG** в папке `dags/`:

```python
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta

def train_model():
    # Ваш код обучения модели
    pass

def evaluate_model():
    # Ваш код оценки модели
    pass

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'ml_pipeline',
    default_args=default_args,
    description='ML Training Pipeline',
    schedule_interval=timedelta(days=1),
)

train_task = PythonOperator(
    task_id='train_model',
    python_callable=train_model,
    dag=dag,
)

evaluate_task = PythonOperator(
    task_id='evaluate_model',
    python_callable=evaluate_model,
    dag=dag,
)

train_task >> evaluate_task
```

### 📊 Работа с большими данными

1. **Откройте Hadoop NameNode**: http://localhost:9870
2. **Используйте PySpark в Jupyter**:

```python
from pyspark.sql import SparkSession

# Создание Spark сессии
spark = SparkSession.builder \
    .appName("MLOps Sandbox") \
    .config("spark.sql.adaptive.enabled", "true") \
    .getOrCreate()

# Загрузка данных
df = spark.read.csv("hdfs://hadoop:8020/jupyter-share/your_data.csv", header=True)

# Обработка данных
result = df.groupBy("category").count()
result.show()
```

## 🗂️ Структура проекта

```
aflow/
├── dags/                    # Airflow DAG'и и Jupyter тетрадки
│   ├── lab1_lr/           # Лабораторная работа 1: Линейная регрессия
│   ├── lab2/              # Лабораторная работа 2: Деревья решений
│   └── analysis_results/  # Результаты анализа моделей
├── config/                 # Конфигурационные файлы
├── plugins/                # Плагины Airflow
├── jupyter-data/          # Данные для Jupyter
├── logs/                  # Логи Airflow
├── docker-compose.yml     # Конфигурация Docker
├── requirements.txt       # Python зависимости
└── README.md             # Это файл
```

## 🔧 Настройка и конфигурация

### Переменные окружения

Создайте файл `.env` в корне проекта:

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

### Пользовательские настройки

- **Изменение портов**: отредактируйте `docker-compose.yml`
- **Добавление сервисов**: добавьте новые сервисы в `docker-compose.yml`
- **Настройка MLflow**: измените переменные окружения в сервисе `mlflow-service`

## 🧪 Примеры использования

### Пример 1: Простой ML пайплайн

1. **Загрузите данные** в MinIO через Console
2. **Создайте тетрадку** в Jupyter для предобработки
3. **Обучите модель** и залогируйте в MLflow
4. **Создайте DAG** в Airflow для автоматизации

### Пример 2: Анализ данных

1. **Используйте существующие тетрадки** из папки `dags/`
2. **Изучите примеры** в `lab1_lr/` и `lab2/`
3. **Адаптируйте код** под ваши данные

### Пример 3: MLOps пайплайн

1. **Создайте полный пайплайн** от данных до развертывания
2. **Используйте MLflow** для версионирования моделей
3. **Настройте мониторинг** через Airflow

## 🚨 Устранение неполадок

### Проблема: Сервисы не запускаются

```bash
# Проверьте статус
docker-compose ps

# Посмотрите логи
docker-compose logs [service-name]

# Перезапустите сервис
docker-compose restart [service-name]
```

### Проблема: MinIO недоступен

```bash
# Проверьте подключение
python test-minio.py

# Пересоздайте bucket
python init-minio.py
```

### Проблема: MLflow не подключается к MinIO

```bash
# Проверьте переменные окружения
docker-compose exec mlflow-service env | grep AWS

# Перезапустите MLflow
docker-compose restart mlflow-service
```

## 📖 Полезные команды

```bash
# Управление проектом
docker-compose up -d          # Запуск
docker-compose down           # Остановка
docker-compose restart        # Перезапуск
docker-compose logs -f        # Просмотр логов

# Проверка состояния
docker-compose ps             # Статус сервисов
docker system df              # Использование диска
docker stats                  # Статистика контейнеров

# Очистка
docker-compose down -v        # Удаление volumes
docker system prune           # Очистка неиспользуемых ресурсов
```

## 🔄 Обновление проекта

```bash
# Остановите проект
docker-compose down

# Обновите код
git pull origin main

# Пересоберите и запустите
docker-compose up -d --build
```

## 🤝 Вклад в проект

1. **Fork** репозитория
2. **Создайте ветку** для новой функции
3. **Внесите изменения** и протестируйте
4. **Создайте Pull Request**

## 📞 Поддержка

- **Документация**: `minio-setup.md`, `MIGRATION-GUIDE.md`
- **Проблемы**: создайте Issue в репозитории
- **Вопросы**: используйте Discussions

## 📄 Лицензия

Этот проект распространяется под лицензией MIT. См. файл `LICENSE` для подробностей.

---

**🎉 Готово! Теперь у вас есть полнофункциональная MLOps песочница для экспериментов и обучения.**

**💡 Совет**: Начните с изучения примеров в папке `dags/` и постепенно создавайте собственные пайплайны.