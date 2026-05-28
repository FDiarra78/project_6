import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

# Функция для получения моды
def mode_value(column):
    data = column.dropna()
    if len(data) == 0:
        return None
    mode_result = data.mode()
    if len(mode_result) > 0:
        return mode_result.iloc[0]
    return None

# Сохраняем в файл (каждая строка начинается с названия параметра)
with open('мода_значения.txt', 'w', encoding='utf-8') as f:
    f.write("МОДА ПАРАМЕТРОВ\n")
    f.write("-" * 30 + "\n")
    
    for col in df.columns:
        mode_val = mode_value(df[col])
        if mode_val is not None:
            if isinstance(mode_val, (int, float)):
                f.write(f"{col} {mode_val:.2f}\n")
            else:
                f.write(f"{col} {mode_val}\n")
        else:
            f.write(f"{col} Нет данных\n")

print("✓ Файл 'мода_значения.txt' создан")