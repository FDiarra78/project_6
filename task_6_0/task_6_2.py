import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

# ===== 1. Средние значения =====
средние = df.mean(numeric_only=True)

# Сохраняем в файл (каждая строка начинается с названия параметра)
with open('средние_значения.txt', 'w', encoding='utf-8') as f:
    for столбец, значение in средние.items():
        f.write(f"{столбец} {значение:.2f}\n")

print("✓ 'средние_значения.txt' создан")

# ===== 2. Медианы =====
def медиана(данные):
    отсортированные = sorted(данные.dropna())
    n = len(отсортированные)
    if n % 2 == 1:
        return отсортированные[(n + 1) // 2 - 1]
    else:
        поз1 = n // 2
        поз2 = n // 2 + 1
        return (отсортированные[поз1 - 1] + отсортированные[поз2 - 1]) / 2

# Сохраняем медианы в файл
with open('медианы_значения.txt', 'w', encoding='utf-8') as f:
    for столбец in df.columns:
        if df[столбец].dtype in ['int64', 'float64']:
            f.write(f"{столбец} {медиана(df[столбец]):.2f}\n")

print("✓ 'медианы_значения.txt' создан")