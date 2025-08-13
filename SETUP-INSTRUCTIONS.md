# 🚨 Важно! Создайте файл .env перед запуском

## Проблема
Airflow не может запуститься без правильных переменных окружения.

## Решение
Создайте файл `.env` в корне проекта (рядом с `docker-compose.yml`) со следующим содержимым:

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

## Как создать файл .env

### В Windows (PowerShell):
```powershell
New-Item -Path ".env" -ItemType File
Add-Content -Path ".env" -Value "# MinIO Configuration"
Add-Content -Path ".env" -Value "MINIO_ROOT_USER=minioadmin"
Add-Content -Path ".env" -Value "MINIO_ROOT_PASSWORD=minioadmin"
Add-Content -Path ".env" -Value ""
Add-Content -Path ".env" -Value "# Airflow Configuration"
Add-Content -Path ".env" -Value "AIRFLOW_UID=50000"
Add-Content -Path ".env" -Value "AIRFLOW_PROJ_DIR=."
Add-Content -Path ".env" -Value "_AIRFLOW_WWW_USER_USERNAME=airflow"
Add-Content -Path ".env" -Value "_AIRFLOW_WWW_USER_PASSWORD=airflow"
Add-Content -Path ".env" -Value ""
Add-Content -Path ".env" -Value "# MLflow Configuration"
Add-Content -Path ".env" -Value "MLFLOW_TRACKING_URI=http://localhost:5050"
```

### В Windows (Command Prompt):
```cmd
echo # MinIO Configuration > .env
echo MINIO_ROOT_USER=minioadmin >> .env
echo MINIO_ROOT_PASSWORD=minioadmin >> .env
echo. >> .env
echo # Airflow Configuration >> .env
echo AIRFLOW_UID=50000 >> .env
echo AIRFLOW_PROJ_DIR=. >> .env
echo _AIRFLOW_WWW_USER_USERNAME=airflow >> .env
echo _AIRFLOW_WWW_USER_PASSWORD=airflow >> .env
echo. >> .env
echo # MLflow Configuration >> .env
echo MLFLOW_TRACKING_URI=http://localhost:5050 >> .env
```

### Вручную:
1. Откройте любой текстовый редактор (Notepad, VS Code, etc.)
2. Скопируйте содержимое выше
3. Сохраните как `.env` в корне проекта

## После создания .env файла

1. **Остановите все контейнеры:**
   ```bash
   docker-compose down
   ```

2. **Пересоберите образ:**
   ```bash
   docker-compose build --no-cache
   ```

3. **Запустите проект:**
   ```bash
   docker-compose up -d
   ```

## Проверка

После запуска проверьте:
- `docker-compose ps` - все сервисы должны быть в статусе "Up"
- `docker-compose logs airflow-init` - не должно быть ошибок
- Airflow должен быть доступен по адресу http://localhost:8080

## Если проблемы остаются

1. **Проверьте права доступа** к папкам `logs/`, `dags/`, `plugins/`
2. **Убедитесь, что Docker Desktop** имеет достаточно памяти (минимум 4GB)
3. **Проверьте, что порты** 8080, 5050, 9000, 9001 не заняты другими сервисами
