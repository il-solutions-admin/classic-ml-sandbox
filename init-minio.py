#!/usr/bin/env python3
"""
Скрипт для инициализации MinIO хранилища
Создает bucket 'mlops-check' и структуру для MLflow
"""

import os
import boto3
from botocore.exceptions import ClientError
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def init_minio():
    """Инициализация MinIO хранилища"""
    
    # Конфигурация MinIO
    endpoint_url = os.getenv('AWS_ENDPOINT_URL', 'http://localhost:9000')
    access_key = os.getenv('AWS_ACCESS_KEY_ID', 'minioadmin')
    secret_key = os.getenv('AWS_SECRET_ACCESS_KEY', 'minioadmin')
    region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
    
    logger.info(f"Подключение к MinIO: {endpoint_url}")
    logger.info(f"Access Key: {access_key}")
    logger.info(f"Region: {region}")
    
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
        s3_client.list_buckets()
        logger.info("✅ Успешное подключение к MinIO")
        
        # Создаем bucket для MLops
        bucket_name = 'mlops-check'
        
        try:
            s3_client.create_bucket(Bucket=bucket_name)
            logger.info(f"✅ Bucket '{bucket_name}' создан успешно")
        except ClientError as e:
            if e.response['Error']['Code'] == 'BucketAlreadyExists':
                logger.info(f"ℹ️ Bucket '{bucket_name}' уже существует")
            elif e.response['Error']['Code'] == 'BucketAlreadyOwnedByYou':
                logger.info(f"ℹ️ Bucket '{bucket_name}' уже принадлежит вам")
            else:
                logger.error(f"❌ Ошибка при создании bucket: {e}")
                return False
        
        # Создаем структуру папок
        folders = [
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
        
        for folder in folders:
            try:
                s3_client.put_object(
                    Bucket=bucket_name,
                    Key=folder,
                    Body=''
                )
                logger.info(f"✅ Папка '{folder}' создана")
            except Exception as e:
                logger.warning(f"⚠️ Не удалось создать папку '{folder}': {e}")
        
        # Тестируем запись и чтение
        test_key = 'test/connection_test.txt'
        test_content = 'MinIO connection test successful!'
        
        try:
            # Записываем тестовый файл
            s3_client.put_object(
                Bucket=bucket_name,
                Key=test_key,
                Body=test_content.encode('utf-8')
            )
            logger.info(f"✅ Тестовый файл записан: {test_key}")
            
            # Читаем тестовый файл
            response = s3_client.get_object(Bucket=bucket_name, Key=test_key)
            content = response['Body'].read().decode('utf-8')
            
            if content == test_content:
                logger.info("✅ Тест чтения/записи прошел успешно")
            else:
                logger.error("❌ Тест чтения/записи не прошел")
                return False
                
            # Удаляем тестовый файл
            s3_client.delete_object(Bucket=bucket_name, Key=test_key)
            logger.info("✅ Тестовый файл удален")
            
        except Exception as e:
            logger.error(f"❌ Ошибка при тестировании: {e}")
            return False
        
        logger.info("🎉 Инициализация MinIO завершена успешно!")
        return True
        
    except Exception as e:
        logger.error(f"❌ Ошибка подключения к MinIO: {e}")
        return False

def main():
    """Основная функция"""
    print("🚀 Инициализация MinIO хранилища...")
    print("=" * 50)
    
    success = init_minio()
    
    if success:
        print("\n✅ MinIO успешно инициализирован!")
        print("\n📋 Следующие шаги:")
        print("1. Откройте MinIO консоль: http://localhost:9001")
        print("2. Войдите с логином: minioadmin / minioadmin")
        print("3. Проверьте bucket 'mlops-check'")
        print("4. Запустите MLflow: http://localhost:5050")
        print("5. Запустите Jupyter: http://localhost:8888")
    else:
        print("\n❌ Ошибка инициализации MinIO")
        print("Проверьте:")
        print("- Запущен ли MinIO контейнер")
        print("- Правильность переменных окружения")
        print("- Логи контейнера: docker-compose logs minio")

if __name__ == "__main__":
    main()
