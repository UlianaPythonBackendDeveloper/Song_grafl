import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import sounddevice as sd

# --- 1. Математика и Морфинг ---
def heart_func(x):
    # Чтобы избежать ошибок с отрицательными числами, используем abs
    return np.power(np.abs(x)**2, 1/3) + np.sqrt(np.maximum(0, 3 - x**2)) * np.sin(16 * np.pi * x)

def fourier_func(x):
    return sum((1/(2*k+1)) * np.sin((2*k+1)*x) for k in range(5))

# Подготовка данных
x = np.linspace(-1.73, 1.73, 500)
y_start = np.abs(x)           # Начало: Модуль
y_mid = fourier_func(x*2)     # Середина: Ряд Фурье
y_end = heart_func(x)         # Финал: Сердце

# --- 2. Настройка графики ---
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(8, 8))
line, = ax.plot([], [], lw=3, color='#ff007f', shadow=(0, 0, 5)) # Розовое свечение
ax.set_xlim(-2, 2)
ax.set_ylim(-1.5, 2.5)
ax.axis('off') # Убираем оси для красоты

title = ax.text(0.5, 0.95, "", transform=ax.transAxes, ha="center", fontsize=15, color='white')

# --- 3. Звуковой движок (Real-time) ---
sample_rate = 44100
def play_tone(freq, duration=0.05):
    t = np.linspace(0, duration, int(sample_rate * duration))
    wave = 0.2 * np.sin(2 * np.pi * freq * t)
    sd.play(wave, sample_rate)

# --- 4. Функция анимации ---
def update(frame):
    # Фаза 1: Рисуем модуль
    if frame < 100:
        alpha = frame / 100
        curr_y = y_start
        line.set_data(x[:int(alpha*500)], curr_y[:int(alpha*500)])
        title.set_text("Doubt and Logic: f(x) = |x|")
        freq = 440
        
    # Фаза 2: Морфинг в Фурье
    elif frame < 200:
        alpha = (frame - 100) / 100
        curr_y = (1 - alpha) * y_start + alpha * y_mid
        line.set_data(x, curr_y)
        line.set_color('cyan')
        title.set_text("Finding the Rhythm...")
        freq = 440 + (alpha * 220)
        
    # Фаза 3: Морфинг в СЕРДЦЕ
    else:
        alpha = (frame - 200) / 100
        curr_y = (1 - alpha) * y_mid + alpha * y_end
        line.set_data(x, curr_y)
        line.set_color('#ff1493')
        title.set_text("Math is Love: f(x) = Heart")
        freq = 660 - (alpha * 140)

    # Играем звук, зависящий от "сложности" графика
    if frame % 5 == 0: 
        play_tone(freq)
        
    return line, title

ani = FuncAnimation(fig, update, frames=300, interval=30, blit=True, repeat=False)

print("Запуск математического признания...")
plt.show()
