#!/usr/bin/env python3
"""
Скрипт для проверки статуса MinIO и существующей структуры
"""

import os
import boto3
from botocore.exceptions import ClientError
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_minio_status():
    """Проверка статуса MinIO и существующей структуры"""
    
    # Конфигурация MinIO
    endpoint_url = os.getenv('AWS_ENDPOINT_URL', 'http://localhost:9000')
    access_key = os.getenv('AWS_ACCESS_KEY_ID', 'minioadmin')
    secret_key = os.getenv('AWS_SECRET_ACCESS_KEY', 'minioadmin')
    region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
    
    print("🔍 Проверка статуса MinIO...")
    print("=" * 50)
    
    try:
        # Создаем клиент S3
        s3_client = boto3.client(
            's3',
            endpoint_url=endpoint_url,
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
            config=boto3.session.Config(signature_version='s3v4')
        )
        
        # Проверяем подключение
        response = s3_client.list_buckets()
        buckets = [bucket['Name'] for bucket in response['Buckets']]
        
        print(f"✅ Подключение к MinIO: {endpoint_url}")
        print(f"🔑 Access Key: {access_key}")
        print(f"🌍 Region: {region}")
        print(f"📦 Доступные buckets: {buckets}")
        
        # Проверяем основной bucket
        bucket_name = 'mlops-check'
        if bucket_name in buckets:
            print(f"\n✅ Bucket '{bucket_name}' найден")
            
            # Проверяем структуру папок
            expected_folders = [
                'mlflow/',
                'mlflow/artifacts/',
                'mlflow/models/',
                'data/',
                'data/raw/',
                'data/processed/',
                'data/models/',
                'logs/',
                'temp/'
            ]
            
            print(f"\n📁 Проверка структуры папок в '{bucket_name}':")
            
            existing_folders = []
            missing_folders = []
            
            for folder in expected_folders:
                try:
                    s3_client.head_object(Bucket=bucket_name, Key=folder)
                    print(f"  ✅ {folder}")
                    existing_folders.append(folder)
                except ClientError as e:
                    if e.response['Error']['Code'] == '404':
                        print(f"  ❌ {folder} - отсутствует")
                        missing_folders.append(folder)
                    else:
                        print(f"  ⚠️ {folder} - ошибка проверки: {e}")
            
            # Проверяем содержимое
            print(f"\n📊 Статистика:")
            print(f"  - Всего папок: {len(expected_folders)}")
            print(f"  - Существующих: {len(existing_folders)}")
            print(f"  - Отсутствующих: {len(missing_folders)}")
            
            if missing_folders:
                print(f"\n⚠️ Отсутствующие папки:")
                for folder in missing_folders:
                    print(f"  - {folder}")
                print(f"\n💡 Запустите 'python init-minio.py' для создания недостающих папок")
            else:
                print(f"\n🎉 Все папки созданы! MinIO готов к использованию.")
            
            # Тестируем подключение
            print(f"\n🧪 Тестирование подключения...")
            try:
                test_key = 'test/status_check.txt'
                test_content = 'Status check successful!'
                
                # Запись
                s3_client.put_object(
                    Bucket=bucket_name,
                    Key=test_key,
                    Body=test_content.encode('utf-8')
                )
                print(f"  ✅ Запись в MinIO: успешно")
                
                # Чтение
                response = s3_client.get_object(Bucket=bucket_name, Key=test_key)
                content = response['Body'].read().decode('utf-8')
                if content == test_content:
                    print(f"  ✅ Чтение из MinIO: успешно")
                else:
                    print(f"  ❌ Чтение из MinIO: ошибка")
                
                # Удаление
                s3_client.delete_object(Bucket=bucket_name, Key=test_key)
                print(f"  ✅ Удаление из MinIO: успешно")
                
                print(f"\n🎯 MinIO полностью функционален!")
                
            except Exception as e:
                print(f"  ❌ Ошибка тестирования: {e}")
                
        else:
            print(f"\n❌ Bucket '{bucket_name}' не найден")
            print(f"💡 Запустите 'python init-minio.py' для создания bucket")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Ошибка подключения к MinIO: {e}")
        print(f"\n🔧 Проверьте:")
        print(f"  - Запущен ли MinIO контейнер: docker-compose ps minio")
        print(f"  - Логи MinIO: docker-compose logs minio")
        print(f"  - Переменные окружения в .env файле")
        return False

def main():
    """Основная функция"""
    success = check_minio_status()
    
    if success:
        print(f"\n📋 Следующие шаги:")
        print(f"1. 🌐 MinIO консоль: http://localhost:9001")
        print(f"2. 🔑 Логин: minioadmin / minioadmin")
        print(f"3. 🚀 MLflow: http://localhost:5050")
        print(f"4. 📓 Jupyter: http://localhost:8888")
        print(f"5. 🌪️ Airflow: http://localhost:8080")
    else:
        print(f"\n❌ MinIO недоступен. Проверьте конфигурацию.")

if __name__ == "__main__":
    main()
