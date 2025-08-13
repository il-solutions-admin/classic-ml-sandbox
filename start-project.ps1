# PowerShell скрипт для запуска проекта с MinIO

Write-Host "🚀 Запуск проекта с MinIO..." -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

# Проверяем, установлен ли Docker
try {
    $dockerVersion = docker --version
    Write-Host "✅ Docker доступен: $dockerVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Docker не установлен. Установите Docker Desktop и попробуйте снова." -ForegroundColor Red
    exit 1
}

# Проверяем, установлен ли Docker Compose
try {
    $composeVersion = docker-compose --version
    Write-Host "✅ Docker Compose доступен: $composeVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Docker Compose не установлен. Установите Docker Compose и попробуйте снова." -ForegroundColor Red
    exit 1
}

# Останавливаем существующие контейнеры
Write-Host "🛑 Останавливаем существующие контейнеры..." -ForegroundColor Yellow
docker-compose down

# Запускаем проект
Write-Host "🚀 Запускаем проект..." -ForegroundColor Yellow
docker-compose up -d

# Ждем, пока MinIO запустится
Write-Host "⏳ Ждем запуска MinIO..." -ForegroundColor Yellow
Start-Sleep -Seconds 30

# Проверяем статус сервисов
Write-Host "🔍 Проверяем статус сервисов..." -ForegroundColor Yellow
docker-compose ps

Write-Host ""
Write-Host "🎉 Проект запущен!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Доступные сервисы:" -ForegroundColor Cyan
Write-Host "- MinIO API: http://localhost:9000" -ForegroundColor White
Write-Host "- MinIO Console: http://localhost:9001 (minioadmin/minioadmin)" -ForegroundColor White
Write-Host "- MLflow: http://localhost:5050" -ForegroundColor White
Write-Host "- Jupyter: http://localhost:8888" -ForegroundColor White
Write-Host "- Airflow: http://localhost:8080 (airflow/airflow)" -ForegroundColor White
Write-Host "- Hadoop NameNode: http://localhost:9870" -ForegroundColor White
Write-Host ""
Write-Host "🔧 Следующие шаги:" -ForegroundColor Cyan
Write-Host "1. Откройте MinIO Console: http://localhost:9001" -ForegroundColor White
Write-Host "2. Войдите с учетными данными: minioadmin / minioadmin" -ForegroundColor White
Write-Host "3. Создайте bucket 'mlops-check' для MLflow" -ForegroundColor White
Write-Host "4. Запустите скрипт инициализации: python init-minio.py" -ForegroundColor White
Write-Host ""
Write-Host "🧪 Для тестирования подключения: python test-minio.py" -ForegroundColor White

# Открываем MinIO Console в браузере
Write-Host ""
Write-Host "🌐 Открываем MinIO Console в браузере..." -ForegroundColor Yellow
Start-Process "http://localhost:9001"
