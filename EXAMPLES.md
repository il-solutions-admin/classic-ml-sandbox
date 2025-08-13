# 🧪 Практические примеры использования MLOps Песочницы

Этот файл содержит готовые примеры и шаблоны для быстрого старта работы с песочницей.

## 🚀 Быстрый старт за 5 минут

### 1. Запуск песочницы

```bash
# Клонируйте и запустите
git clone <your-repo>
cd aflow
docker-compose up -d

# Подождите 2-3 минуты и откройте:
# - MinIO Console: http://localhost:9001 (minioadmin/minioadmin)
# - Jupyter: http://localhost:8888
# - MLflow: http://localhost:5050
```

### 2. Первый эксперимент

```python
# В Jupyter создайте новую тетрадку
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import mlflow

# Генерируем тестовые данные
np.random.seed(42)
X = np.random.randn(1000, 5)
y = X @ np.array([1.5, -0.5, 2.0, -1.0, 0.8]) + np.random.randn(1000) * 0.1

# Разделяем данные
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Настраиваем MLflow
mlflow.set_tracking_uri("http://localhost:5050")
mlflow.set_experiment("quick_start")

# Обучаем модель
with mlflow.start_run():
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Логируем параметры
    mlflow.log_param("test_size", 0.2)
    mlflow.log_param("random_state", 42)
    
    # Логируем метрики
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    mlflow.log_metric("train_r2", train_score)
    mlflow.log_metric("test_r2", test_score)
    
    # Сохраняем модель
    mlflow.sklearn.log_model(model, "linear_regression")
    
    print(f"Train R²: {train_score:.4f}")
    print(f"Test R²: {test_score:.4f}")
```

## 📊 Работа с данными

### Загрузка данных в MinIO

```python
import boto3
import pandas as pd
from io import StringIO

# Подключение к MinIO
s3_client = boto3.client(
    's3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='minioadmin',
    aws_secret_access_key='minioadmin',
    region_name='us-east-1'
)

# Создаем тестовые данные
df = pd.DataFrame({
    'feature1': np.random.randn(1000),
    'feature2': np.random.randn(1000),
    'target': np.random.randn(1000)
})

# Сохраняем в MinIO
csv_buffer = StringIO()
df.to_csv(csv_buffer, index=False)
s3_client.put_object(
    Bucket='mlops-check',
    Key='data/sample_dataset.csv',
    Body=csv_buffer.getvalue()
)

print("Данные загружены в MinIO!")
```

### Чтение данных из MinIO

```python
# Читаем данные из MinIO
response = s3_client.get_object(
    Bucket='mlops-check', 
    Key='data/sample_dataset.csv'
)
df = pd.read_csv(response['Body'])

print(f"Загружено {len(df)} строк")
print(df.head())
```

## 🧪 Эксперименты с MLflow

### Эксперимент с гиперпараметрами

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV
import mlflow

# Настройка MLflow
mlflow.set_tracking_uri("http://localhost:5050")
mlflow.set_experiment("hyperparameter_tuning")

# Параметры для поиска
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [5, 10, None],
    'min_samples_split': [2, 5, 10]
}

# Поиск лучших параметров
grid_search = GridSearchCV(
    RandomForestRegressor(random_state=42),
    param_grid,
    cv=3,
    scoring='r2'
)

with mlflow.start_run():
    grid_search.fit(X_train, y_train)
    
    # Логируем лучшие параметры
    for param, value in grid_search.best_params_.items():
        mlflow.log_param(f"best_{param}", value)
    
    # Логируем результаты
    mlflow.log_metric("best_cv_score", grid_search.best_score_)
    mlflow.log_metric("test_score", grid_search.score(X_test, y_test))
    
    # Сохраняем лучшую модель
    mlflow.sklearn.log_model(grid_search.best_estimator_, "best_rf")
    
    print(f"Лучшие параметры: {grid_search.best_params_}")
    print(f"Лучший CV score: {grid_search.best_score_:.4f}")
```

### Сравнение моделей

```python
from sklearn.linear_model import Ridge, Lasso
from sklearn.ensemble import GradientBoostingRegressor

models = {
    'Linear Regression': LinearRegression(),
    'Ridge': Ridge(alpha=1.0),
    'Lasso': Lasso(alpha=0.1),
    'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
    'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42)
}

mlflow.set_experiment("model_comparison")

for name, model in models.items():
    with mlflow.start_run(run_name=name):
        # Обучаем модель
        model.fit(X_train, y_train)
        
        # Оцениваем
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        
        # Логируем
        mlflow.log_param("model_name", name)
        mlflow.log_metric("train_r2", train_score)
        mlflow.log_metric("test_r2", test_score)
        
        # Сохраняем модель
        mlflow.sklearn.log_model(model, name.lower().replace(' ', '_'))
        
        print(f"{name}: Train R²={train_score:.4f}, Test R²={test_score:.4f}")
```

## 🔄 Автоматизация с Airflow

### Простой ML пайплайн

Создайте файл `dags/simple_ml_pipeline.py`:

```python
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from airflow.operators.bash_operator import BashOperator
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import mlflow

def generate_data():
    """Генерирует тестовые данные"""
    np.random.seed(42)
    X = np.random.randn(1000, 5)
    y = X @ np.array([1.5, -0.5, 2.0, -1.0, 0.8]) + np.random.randn(1000) * 0.1
    
    df = pd.DataFrame(X, columns=[f'feature_{i}' for i in range(5)])
    df['target'] = y
    
    # Сохраняем данные
    df.to_csv('/tmp/generated_data.csv', index=False)
    print("Данные сгенерированы и сохранены")

def train_model():
    """Обучает модель"""
    # Загружаем данные
    df = pd.read_csv('/tmp/generated_data.csv')
    X = df.drop('target', axis=1)
    y = df['target']
    
    # Обучаем модель
    model = LinearRegression()
    model.fit(X, y)
    
    # Логируем в MLflow
    mlflow.set_tracking_uri("http://mlflow-service:5000")
    mlflow.set_experiment("airflow_pipeline")
    
    with mlflow.start_run():
        mlflow.log_param("data_size", len(df))
        mlflow.log_metric("train_r2", model.score(X, y))
        mlflow.sklearn.log_model(model, "airflow_model")
    
    print("Модель обучена и залогирована")

def evaluate_model():
    """Оценивает модель"""
    # Здесь можно добавить логику оценки
    print("Модель оценена")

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
    'simple_ml_pipeline',
    default_args=default_args,
    description='Простой ML пайплайн',
    schedule_interval=timedelta(hours=1),
    catchup=False
)

# Задачи
generate_task = PythonOperator(
    task_id='generate_data',
    python_callable=generate_data,
    dag=dag
)

train_task = PythonOperator(
    task_id='train_model',
    python_callable=train_model,
    dag=dag
)

evaluate_task = PythonOperator(
    task_id='evaluate_model',
    python_callable=evaluate_model,
    dag=dag
)

# Последовательность выполнения
generate_task >> train_task >> evaluate_task
```

## 📈 Мониторинг и логирование

### Настройка логирования

```python
import logging
import mlflow

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# В MLflow эксперименте
with mlflow.start_run():
    logger.info("Начинаем эксперимент")
    
    # Ваш код...
    
    logger.info("Эксперимент завершен")
    mlflow.log_param("status", "completed")
```

### Отслеживание метрик

```python
import time
from sklearn.metrics import mean_squared_error, r2_score

def train_with_monitoring(model, X_train, y_train, X_val, y_val):
    """Обучение с мониторингом"""
    start_time = time.time()
    
    # Обучение
    model.fit(X_train, y_train)
    training_time = time.time() - start_time
    
    # Предсказания
    y_pred_train = model.predict(X_train)
    y_pred_val = model.predict(X_val)
    
    # Метрики
    train_mse = mean_squared_error(y_train, y_pred_train)
    val_mse = mean_squared_error(y_val, y_pred_val)
    train_r2 = r2_score(y_train, y_pred_train)
    val_r2 = r2_score(y_val, y_pred_val)
    
    # Логируем в MLflow
    mlflow.log_metric("training_time", training_time)
    mlflow.log_metric("train_mse", train_mse)
    mlflow.log_metric("val_mse", val_mse)
    mlflow.log_metric("train_r2", train_r2)
    mlflow.log_metric("val_r2", val_r2)
    
    return model, {
        'training_time': training_time,
        'train_mse': train_mse,
        'val_mse': val_mse,
        'train_r2': train_r2,
        'val_r2': val_r2
    }
```

## 🔧 Полезные утилиты

### Проверка состояния сервисов

```python
import requests
import time

def check_services():
    """Проверяет доступность всех сервисов"""
    services = {
        'MinIO API': 'http://localhost:9000/minio/health/live',
        'MinIO Console': 'http://localhost:9001',
        'MLflow': 'http://localhost:5050',
        'Jupyter': 'http://localhost:8888',
        'Airflow': 'http://localhost:8080'
    }
    
    for name, url in services.items():
        try:
            response = requests.get(url, timeout=5)
            status = "✅ Доступен" if response.status_code == 200 else "❌ Ошибка"
            print(f"{name}: {status}")
        except:
            print(f"{name}: ❌ Недоступен")

# Проверяем каждые 30 секунд
while True:
    print(f"\nПроверка сервисов: {time.strftime('%H:%M:%S')}")
    check_services()
    time.sleep(30)
```

### Автоматическая очистка

```python
import boto3
from datetime import datetime, timedelta

def cleanup_old_experiments(days_old=30):
    """Удаляет старые эксперименты из MLflow"""
    # Подключение к MinIO
    s3_client = boto3.client(
        's3',
        endpoint_url='http://localhost:9000',
        aws_access_key_id='minioadmin',
        aws_secret_access_key='minioadmin',
        region_name='us-east-1'
    )
    
    cutoff_date = datetime.now() - timedelta(days=days_old)
    
    # Получаем список объектов
    response = s3_client.list_objects_v2(
        Bucket='mlops-check',
        Prefix='mlflow/'
    )
    
    for obj in response.get('Contents', []):
        if obj['LastModified'].replace(tzinfo=None) < cutoff_date:
            s3_client.delete_object(
                Bucket='mlops-check',
                Key=obj['Key']
            )
            print(f"Удален: {obj['Key']}")
    
    print("Очистка завершена")

# Запускаем очистку
cleanup_old_experiments(7)  # Удаляем эксперименты старше 7 дней
```

## 🎯 Следующие шаги

1. **Изучите существующие примеры** в папке `dags/`
2. **Создайте свой первый эксперимент** используя шаблоны выше
3. **Настройте автоматизацию** через Airflow
4. **Изучите MLflow UI** для анализа экспериментов
5. **Добавьте мониторинг** и алерты

## 💡 Советы

- **Начинайте с простого** - не пытайтесь сразу создать сложный пайплайн
- **Используйте MLflow** для всех экспериментов - это поможет отслеживать прогресс
- **Тестируйте локально** перед добавлением в Airflow
- **Логируйте все** - параметры, метрики, артефакты
- **Используйте версионирование** для данных и моделей

---

**🚀 Теперь у вас есть все необходимое для создания собственных MLOps экспериментов!**
