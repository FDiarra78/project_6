import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

# Список колонок и их единицы измерения
единицы = {
    'boar_id': '',
    'age_years': 'years',
    'weight_kg': 'kg',
    'length_cm': 'cm',
    'shoulder_height_cm': 'cm',
    'tusk_length_cm': 'cm',
    'litter_size': '',
    'health_score': '',
    'territory_ha': 'ha'
}

print("=" * 70)
print("РАЗБИВКА ПО ПЕРЦЕНТИЛЯМ ДЛЯ ВСЕХ КОЛОНОК")
print("=" * 70)

# Сохраняем в файл
with open(r'C:\Users\Huawei\Downloads\перцентили_результаты.txt', 'w', encoding='utf-8') as f:
    f.write("РАЗБИВКА ПО ПЕРЦЕНТИЛЯМ\n")
    f.write("=" * 50 + "\n\n")
    
    for колонка in df.columns:
        # Пропускаем текстовые колонки (например, gender)
        if df[колонка].dtype in ['int64', 'float64']:
            
            # Получаем единицу измерения
            unit = единицы.get(колонка, '')
            
            print(f"\n--- {колонка} ---")
            f.write(f"{колонка}:\n")
            
            # Q1 (25-й перцентиль)
            q1 = df[колонка].quantile(0.25)
            print(f"  Percentile 25 (Q1):\t{q1:.1f} {unit}")
            f.write(f"  Percentile 25 (Q1): {q1:.1f} {unit}\n")
            
            # Q2 - Медиана (50-й перцентиль)
            median = df[колонка].quantile(0.50)
            print(f"  Median 50 (Q2):\t{median:.1f} {unit}")
            f.write(f"  Median 50 (Q2): {median:.1f} {unit}\n")
            
            # Q3 (75-й перцентиль)
            q3 = df[колонка].quantile(0.75)
            print(f"  Percentile 75 (Q3):\t{q3:.1f} {unit}")
            f.write(f"  Percentile 75 (Q3): {q3:.1f} {unit}\n")
            
            # 90-й перцентиль
            p90 = df[колонка].quantile(0.90)
            print(f"  Percentile 90:\t{p90:.1f} {unit}")
            f.write(f"  Percentile 90: {p90:.1f} {unit}\n")
            
            # 95-й перцентиль
            p95 = df[колонка].quantile(0.95)
            print(f"  Percentile 95:\t{p95:.1f} {unit}")
            f.write(f"  Percentile 95: {p95:.1f} {unit}\n")
            
            # Максимум (100-й перцентиль)
            maximum = df[колонка].quantile(1.00)
            print(f"  Max:\t\t{maximum:.1f} {unit}")
            f.write(f"  Max: {maximum:.1f} {unit}\n")
            
            # IQR (Interquartile Range)
            iqr = q3 - q1
            print(f"  IQR (Q3-Q1):\t{iqr:.1f} {unit}")
            f.write(f"  IQR (Q3-Q1): {iqr:.1f} {unit}\n")
            
            f.write("\n")

print("\n" + "=" * 70)
print("✓ Файл 'перцентили_результаты.txt' создан")
print("=" * 70)