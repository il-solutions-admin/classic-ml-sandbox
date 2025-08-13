#!/usr/bin/env python3
"""
Простой скрипт для тестирования подключения к MinIO
"""

import boto3
import requests

def test_minio_connection():
    """Тестирование подключения к MinIO"""
    
    print("🔍 Тестирование подключения к MinIO...")
    print("=" * 50)
    
    # Тест 1: Проверка доступности MinIO API
    try:
        response = requests.get('http://localhost:9000/minio/health/live', timeout=5)
        if response.status_code == 200:
            print("✅ MinIO API доступен")
        else:
            print(f"❌ MinIO API недоступен (статус: {response.status_code})")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Ошибка подключения к MinIO API: {e}")
        return False
    
    # Тест 2: Проверка подключения через boto3
    try:
        s3_client = boto3.client(
            's3',
            endpoint_url='http://localhost:9000',
            aws_access_key_id='minioadmin',
            aws_secret_access_key='minioadmin',
            region_name='us-east-1'
        )
        
        # Пробуем получить список bucket'ов
        response = s3_client.list_buckets()
        print("✅ Подключение к MinIO через boto3 успешно")
        print(f"📁 Найдено bucket'ов: {len(response['Buckets'])}")
        
        for bucket in response['Buckets']:
            print(f"   - {bucket['Name']}")
            
    except Exception as e:
        print(f"❌ Ошибка подключения через boto3: {e}")
        return False
    
    # Тест 3: Проверка MinIO Console
    try:
        response = requests.get('http://localhost:9001', timeout=5)
        if response.status_code == 200:
            print("✅ MinIO Console доступен")
        else:
            print(f"❌ MinIO Console недоступен (статус: {response.status_code})")
    except requests.exceptions.RequestException as e:
        print(f"❌ Ошибка подключения к MinIO Console: {e}")
    
    print("\n🎉 Тестирование завершено!")
    return True

if __name__ == "__main__":
    success = test_minio_connection()
    
    if success:
        print("\n✅ MinIO работает корректно!")
        print("\n📋 Доступные сервисы:")
        print("- MinIO API: http://localhost:9000")
        print("- MinIO Console: http://localhost:9001")
        print("- MLflow: http://localhost:5050")
        print("- Jupyter: http://localhost:8888")
        print("- Airflow: http://localhost:8080")
    else:
        print("\n❌ Обнаружены проблемы с MinIO")
        print("Проверьте, что сервис запущен: docker-compose up -d")
