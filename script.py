import cv2
import numpy as np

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

# Загружаем изображение
img = cv2.imread('input.jpg')

if img is None:
    print("Ошибка: не удалось загрузить изображение input.jpg")
    exit(1)

# Дополняем изображение до соотношения 16:10
padded_img = pad_to_aspect_ratio(img, target_ratio=16/10)

# Сохраняем результат
cv2.imwrite('output.jpg', padded_img)

print(f"Исходные размеры: {img.shape[1]}x{img.shape[0]}")
print(f"Итоговые размеры: {padded_img.shape[1]}x{padded_img.shape[0]}")
print(f"Соотношение сторон: {padded_img.shape[1]/padded_img.shape[0]:.2f}")
