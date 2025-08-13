#!/bin/bash

echo "🚀 Запуск проекта с MinIO..."
echo "================================"

# Проверяем, установлен ли Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker не установлен. Установите Docker и попробуйте снова."
    exit 1
fi

# Проверяем, установлен ли Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose не установлен. Установите Docker Compose и попробуйте снова."
    exit 1
fi

echo "✅ Docker и Docker Compose доступны"

# Останавливаем существующие контейнеры
echo "🛑 Останавливаем существующие контейнеры..."
docker-compose down

# Запускаем проект
echo "🚀 Запускаем проект..."
docker-compose up -d

# Ждем, пока MinIO запустится
echo "⏳ Ждем запуска MinIO..."
sleep 30

# Проверяем статус сервисов
echo "🔍 Проверяем статус сервисов..."
docker-compose ps

echo ""
echo "🎉 Проект запущен!"
echo ""
echo "📋 Доступные сервисы:"
echo "- MinIO API: http://localhost:9000"
echo "- MinIO Console: http://localhost:9001 (minioadmin/minioadmin)"
echo "- MLflow: http://localhost:5050"
echo "- Jupyter: http://localhost:8888"
echo "- Airflow: http://localhost:8080 (airflow/airflow)"
echo "- Hadoop NameNode: http://localhost:9870"
echo ""
echo "🔧 Следующие шаги:"
echo "1. Откройте MinIO Console: http://localhost:9001"
echo "2. Войдите с учетными данными: minioadmin / minioadmin"
echo "3. Создайте bucket 'mlops-check' для MLflow"
echo "4. Запустите скрипт инициализации: python init-minio.py"
echo ""
echo "🧪 Для тестирования подключения: python test-minio.py"
