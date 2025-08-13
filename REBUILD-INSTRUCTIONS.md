# 🔧 Инструкции по пересборке проекта

## Что исправлено

1. ✅ **Dockerfile** - pip install теперь выполняется от пользователя `airflow`
2. ✅ **requirements.txt** - убраны дубли и конфликтующие пакеты
3. ✅ **Dockerfile.jupyter** - оптимизирована установка зависимостей
4. ✅ **airflow-init** - упрощена конфигурация

## Пошаговая пересборка

### 1. Остановите все контейнеры
```bash
docker-compose down
```

### 2. Удалите старые образы
```bash
docker-compose down --rmi all
docker system prune -f
```

### 3. Пересоберите образы
```bash
docker-compose build --no-cache
```

### 4. Запустите проект
```bash
docker-compose up -d
```

## Проверка

После запуска проверьте:

```bash
# Статус сервисов
docker-compose ps

# Логи Airflow
docker-compose logs airflow-init

# Логи Jupyter
docker-compose logs jupyter
```

## Ожидаемый результат

- ✅ **airflow-init** должен завершиться успешно
- ✅ **airflow-webserver** должен быть доступен на http://localhost:8080
- ✅ **airflow-scheduler** должен работать
- ✅ **jupyter** должен быть доступен на http://localhost:8888
- ✅ **minio** должен быть доступен на http://localhost:9001
- ✅ **mlflow** должен быть доступен на http://localhost:5050

## Если проблемы остаются

1. **Проверьте .env файл** - он должен содержать все необходимые переменные
2. **Проверьте права доступа** к папкам `logs/`, `dags/`, `plugins/`
3. **Убедитесь, что Docker Desktop** имеет достаточно памяти (минимум 4GB)
4. **Проверьте, что порты** не заняты другими сервисами

## Полезные команды

```bash
# Просмотр логов в реальном времени
docker-compose logs -f [service-name]

# Перезапуск конкретного сервиса
docker-compose restart [service-name]

# Проверка использования ресурсов
docker stats
```
