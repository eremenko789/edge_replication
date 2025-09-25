import cv2
import numpy as np
import argparse
import os
import glob

def pad_to_aspect_ratio(image, target_ratio=16/10, border_type=cv2.BORDER_REPLICATE):
    """
    Дополняет изображение до заданного соотношения сторон
    
    Args:
        image: входное изображение
        target_ratio: целевое соотношение сторон (ширина/высота)
        border_type: тип границы для дополнения
    
    Returns:
        дополненное изображение
    """
    h, w = image.shape[:2]
    current_ratio = w / h
    
    if current_ratio > target_ratio:
        # Изображение слишком широкое - добавляем отступы сверху и снизу
        new_width = w
        new_height = int(w / target_ratio)
        pad_top = (new_height - h) // 2
        pad_bottom = new_height - h - pad_top
        pad_left = 0
        pad_right = 0
    else:
        # Изображение слишком высокое - добавляем отступы слева и справа
        new_height = h
        new_width = int(h * target_ratio)
        pad_left = (new_width - w) // 2
        pad_right = new_width - w - pad_left
        pad_top = 0
        pad_bottom = 0
    
    # Дополняем изображение
    padded_image = cv2.copyMakeBorder(
        image, 
        pad_top, pad_bottom, pad_left, pad_right, 
        borderType=border_type
    )
    
    return padded_image

def main():
    parser = argparse.ArgumentParser(description='Дополняет изображения до заданного соотношения сторон')
    parser.add_argument('input_dir', help='Директория с входными изображениями')
    parser.add_argument('output_dir', help='Директория для сохранения результатов')
    parser.add_argument('--ratio', '-r', type=float, default=16/10, 
                       help='Целевое соотношение сторон (ширина/высота). По умолчанию: 1.6 (16:10)')
    
    args = parser.parse_args()
    
    # Проверяем существование входной директории
    if not os.path.exists(args.input_dir):
        print(f"Ошибка: директория '{args.input_dir}' не существует")
        exit(1)
    
    # Проверяем существование выходной директории
    if not os.path.exists(args.output_dir):
        print(f"Ошибка: директория '{args.output_dir}' не существует")
        exit(1)
    
    # Поддерживаемые форматы изображений
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff', '*.tif']
    
    # Находим все изображения в входной директории
    image_files = []
    for ext in image_extensions:
        image_files.extend(glob.glob(os.path.join(args.input_dir, ext)))
        image_files.extend(glob.glob(os.path.join(args.input_dir, ext.upper())))
    
    if not image_files:
        print(f"Ошибка: в директории '{args.input_dir}' не найдено изображений")
        exit(1)
    
    print(f"Найдено {len(image_files)} изображений для обработки")
    print(f"Целевое соотношение сторон: {args.ratio:.2f}")
    print()
    
    # Обрабатываем каждое изображение
    for image_path in image_files:
        # Загружаем изображение
        img = cv2.imread(image_path)
        
        if img is None:
            print(f"Ошибка: не удалось загрузить изображение {image_path}")
            continue
        
        # Получаем имя файла без расширения
        filename = os.path.splitext(os.path.basename(image_path))[0]
        output_path = os.path.join(args.output_dir, f"{filename}_padded.jpg")
        
        # Дополняем изображение до заданного соотношения сторон
        padded_img = pad_to_aspect_ratio(img, target_ratio=args.ratio)
        
        # Сохраняем результат
        cv2.imwrite(output_path, padded_img)
        
        print(f"Обработано: {os.path.basename(image_path)}")
        print(f"  Исходные размеры: {img.shape[1]}x{img.shape[0]}")
        print(f"  Итоговые размеры: {padded_img.shape[1]}x{padded_img.shape[0]}")
        print(f"  Соотношение сторон: {padded_img.shape[1]/padded_img.shape[0]:.2f}")
        print(f"  Сохранено как: {os.path.basename(output_path)}")
        print()

if __name__ == "__main__":
    main()
