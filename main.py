import matplotlib.pyplot as plt
import numpy as np

print("🚀 Тест построения графиков с matplotlib\n")

# Данные
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = x ** 2 / 50

# Создаём график
plt.figure(figsize=(10, 6))

plt.plot(x, y1, label='sin(x)', linewidth=2)
plt.plot(x, y2, label='cos(x)', linewidth=2)
plt.plot(x, y3, label='x²/50', linewidth=2)

plt.title('Тестовый график matplotlib')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True, alpha=0.3)
plt.legend()

# Важно! Сохраняем в файл, а не показываем окно
plt.savefig('graph.png', dpi=300, bbox_inches='tight')
print("✅ График сохранён как graph.png")

plt.close()

print("\n📊 График успешно создан и сохранён в контейнере.")
print("🎉 Тест завершён успешно!")