#!/usr/bin/env python3
import os
import time
from datetime import datetime

# Путь к фото (генерируется динамически или задаётся вручную)
PHOTO_DIR = "~/sites/Stroy-s-nami/photos"

# Функция получения фото по часу (0-23) -> индекс
# Пример: 0-1 -> 0, 1-2 -> 1, ... (нужно адаптировать под реальные имена)
def get_photo_by_hour(hour):
    # Логика ротации: нужно определить порядок фото
    # Для примера: берём все файлы, сортируем по имени
    photos = sorted([f for f in os.listdir(PHOTO_DIR) if f.endswith('.jpg')])
    if not photos:
        return null
    
    # Простая логика: час % количество фото (или более сложная по времени)
    # Здесь пример: каждый час следующее фото
    idx = hour % len(photos)
    return photos[idx]

# Пример использования
if __name__ == "__main__":
    current_time = datetime.now().hour
    photo = get_photo_by_hour(current_time)
    print(f"Час: {current_time}, Фото: {photo}")

# В реальном скрипте нужно будет:
# 1. Собрать все фото
# 2. Определить порядок (например, по имени или по времени загрузки)
# 3. Выбрать фото по текущему часу
# 4. Записать результат в index.html или использовать JS (но по ТЗ без JS)
# 5. Обновить index.html

print("Скрипт создан. Нужно доработать логику выбора фото.")