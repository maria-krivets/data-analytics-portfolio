import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pandas as pd

# 1. Загружаем данные
df = pd.read_csv('books_all.csv')

print("=== ОБЩАЯ СТАТИСТИКА ===")
print(f"Всего книг: {len(df)}")

# Очищаем цену от значка фунта и переводим в число с плавающей точкой
df['price'] = df['price'].str.replace(r'[^\d.]', '', regex=True).astype(float)

print(f"Средняя цена: £{df['price'].mean():.2f}")
print(f"Самая дорогая книга: {df.loc[df['price'].idxmax(), 'title']} (£{df['price'].max():.2f})")
print(f"Самая дешевая книга: {df.loc[df['price'].idxmin(), 'title']} (£{df['price'].min():.2f})")

print("\n=== РАСПРЕДЕЛЕНИЕ ПО РЕЙТИНГУ ===")
rating_counts = df['rating'].value_counts()
print(rating_counts)

print("\n=== ТОП-5 САМЫХ ДОРОГИХ КНИГ ===")
top_5 = df.nlargest(5, 'price')[['title', 'price', 'rating']]
print(top_5.to_string(index=False))
import matplotlib.pyplot as plt
import seaborn as sns

# Настройка стиля графиков
sns.set_theme(style="whitegrid")

# 1. График распределения рейтингов (Столбики)
plt.figure(figsize=(8, 5))
# Упорядочим рейтинги по возрастанию (One, Two, Three...)
order = ['One', 'Two', 'Three', 'Four', 'Five']
sns.countplot(data=df, x='rating', order=order, palette='viridis')
plt.title('Количество книг по рейтингам')
plt.xlabel('Рейтинг')
plt.ylabel('Количество книг')
plt.savefig('rating_distribution.png') # Сохраняем картинку
plt.show() # Показываем на экране

# 2. График зависимости цены от рейтинга (Точки)
plt.figure(figsize=(8, 5))
sns.stripplot(data=df, x='rating', y='price', order=order, jitter=True, alpha=0.6)
plt.title('Распределение цен по рейтингам')
plt.xlabel('Рейтинг')
plt.ylabel('Цена (£)')
plt.savefig('price_vs_rating.png') # Сохраняем картинку
plt.show() # Показываем на экране