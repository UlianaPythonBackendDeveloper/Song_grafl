import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- 1. Математические функции ---
def heart_func(x):
    return np.power(np.abs(x)**2, 1/3) + np.sqrt(np.maximum(0, 3 - x**2)) * np.sin(16 * np.pi * x)

def fourier_func(x):
    return sum((1/(2*k+1)) * np.sin((2*k+1)*x) for k in range(5))

# Подготовка данных
x = np.linspace(-1.73, 1.73, 500)
y_start = np.abs(x)           
y_mid = fourier_func(x*2)     
y_end = heart_func(x)         

# --- 2. Настройка графики ---
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(8, 8))
# Добавляем "свечение": рисуем одну толстую полупрозрачную линию и одну тонкую яркую
glow, = ax.plot([], [], lw=7, color='#ff007f', alpha=0.3)
line, = ax.plot([], [], lw=2, color='#ff1493')

ax.set_xlim(-2, 2)
ax.set_ylim(-1.5, 2.5)
ax.axis('off') 

title = ax.text(0.5, 0.95, "", transform=ax.transAxes, ha="center", 
                fontsize=16, color='white', fontweight='bold')

# --- 3. Функция анимации ---
def update(frame):
    # Фаза 1: Отрисовка модуля (0-100 кадр)
    if frame < 100:
        alpha = frame / 100
        curr_x, curr_y = x[:int(alpha*500)], y_start[:int(alpha*500)]
        title.set_text("Математика — это порядок...")
        color = '#00ffcc' # Бирюзовый
        
    # Фаза 2: Морфинг в Фурье (100-200 кадр)
    elif frame < 200:
        alpha = (frame - 100) / 100
        curr_x, curr_y = x, (1 - alpha) * y_start + alpha * y_mid
        title.set_text("...который рождает гармонию...")
        color = '#bc13fe' # Фиолетовый
        
    # Фаза 3: Морфинг в Сердце (200-350 кадр)
    else:
        alpha = min(1, (frame - 200) / 100)
        curr_x, curr_y = x, (1 - alpha) * y_mid + alpha * y_end
        title.set_text("...и превращается в искренность.")
        color = '#ff1493' # Ярко-розовый

    line.set_data(curr_x, curr_y)
    line.set_color(color)
    glow.set_data(curr_x, curr_y)
    glow.set_color(color)
    return line, glow, title

# --- 4. Сохранение ---
# 350 кадров при 30 FPS = ~11 секунд видео
total_frames = 350
ani = FuncAnimation(fig, update, frames=total_frames, interval=33, blit=True)

print("Начинаю запись видео. Это может занять пару минут...")
# writer='ffmpeg' использует установленный в системе кодек
ani.save('math_gift.mp4', writer='ffmpeg', fps=30, dpi=150)

print("Готово! Файл 'math_gift.mp4' создан. Можете отправлять!")
