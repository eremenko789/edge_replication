# Cкрипт для дополнения изображений до нужного соотношения сторон

## Подготовка к работе
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Примеры использования
```
# Использование по умолчанию (16:10)
python script.py ./input_images ./output_images

# Задание соотношения 4:3
python script.py ./input_images ./output_images --ratio 4/3

# Задание соотношения 16:9
python script.py ./input_images ./output_images --ratio 16/9

# Короткая форма
python script.py ./input_images ./output_images -r 1.5
```
