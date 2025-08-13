#!/usr/bin/env python3
"""
Скрипт для инициализации MinIO bucket и тестирования подключения
"""

import boto3
from botocore.exceptions import ClientError
import os

def init_minio():
    """Инициализация MinIO bucket для MLflow"""
    
    # Конфигурация MinIO
    minio_config = {
        'endpoint_url': 'http://localhost:9000',
        'aws_access_key_id': 'minioadmin',
        'aws_secret_access_key': 'minioadmin',
        'region_name': 'us-east-1'
    }
    
    # Создание клиента S3
    s3_client = boto3.client('s3', **minio_config)
    
    bucket_name = 'mlops-check'
    
    try:
        # Проверяем, существует ли bucket
        s3_client.head_bucket(Bucket=bucket_name)
        print(f"✅ Bucket '{bucket_name}' уже существует")
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == '404':
            # Bucket не существует, создаем его
            try:
                s3_client.create_bucket(Bucket=bucket_name)
                print(f"✅ Bucket '{bucket_name}' успешно создан")
            except ClientError as create_error:
                print(f"❌ Ошибка при создании bucket: {create_error}")
                return False
        else:
            print(f"❌ Ошибка при проверке bucket: {e}")
            return False
    
    # Создаем структуру папок для MLflow
    try:
        # Создаем папку mlflow в bucket
        s3_client.put_object(
            Bucket=bucket_name,
            Key='mlflow/',
            Body=''
        )
        print("✅ Структура папок для MLflow создана")
        
        # Тестируем запись файла
        test_content = "MinIO connection test successful"
        s3_client.put_object(
            Bucket=bucket_name,
            Key='mlflow/test.txt',
            Body=test_content.encode('utf-8')
        )
        print("✅ Тест записи в MinIO прошел успешно")
        
        # Тестируем чтение файла
        response = s3_client.get_object(Bucket=bucket_name, Key='mlflow/test.txt')
        content = response['Body'].read().decode('utf-8')
        if content == test_content:
            print("✅ Тест чтения из MinIO прошел успешно")
        else:
            print("❌ Ошибка при чтении тестового файла")
            return False
            
    except ClientError as e:
        print(f"❌ Ошибка при создании структуры папок: {e}")
        return False
    
    print("\n🎉 MinIO успешно инициализирован!")
    print(f"📁 Bucket: {bucket_name}")
    print(f"🌐 Endpoint: {minio_config['endpoint_url']}")
    print(f"🔑 Access Key: {minio_config['aws_access_key_id']}")
    
    return True

if __name__ == "__main__":
    print("🚀 Инициализация MinIO...")
    print("=" * 50)
    
    success = init_minio()
    
    if success:
        print("\n✅ MinIO готов к использованию!")
        print("\n📋 Следующие шаги:")
        print("1. Откройте MinIO Console: http://localhost:9001")
        print("2. Войдите с учетными данными: minioadmin / minioadmin")
        print("3. Проверьте bucket 'mlops-check'")
        print("4. Запустите MLflow: http://localhost:5050")
    else:
        print("\n❌ Ошибка при инициализации MinIO")
        print("Проверьте, что MinIO запущен: docker-compose up -d")
