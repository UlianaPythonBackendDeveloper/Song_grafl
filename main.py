import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- Определение функций ---
def get_data(func_name):
    x = np.linspace(-10, 10, 300)
    if func_name == "abs":
        return x, np.abs(x), "f(x) = |x|", "lime"
    elif func_name == "fourier":
        y = sum((1/(2*k+1)) * np.sin((2*k+1)*x) for k in range(13))
        return x, 5 * y, "Fourier Series (Square Wave)", "magenta"
    elif func_name == "heart":
        xh = np.linspace(-np.sqrt(3), np.sqrt(3), 300)
        yh = np.power(xh**2, 1/3) + np.sqrt(3-xh**2) * np.sin(16*np.pi*xh)
        return xh, yh, "Heart Function", "hotpink"
    elif func_name == "am":
        return x, np.sin(x) * np.sin(20*x), "f(x) = sin(x)sin(20x)", "mediumpurple"

funcs = ["abs", "fourier", "heart", "am"]

# --- Настройка анимации ---
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(8, 6))
line, = ax.plot([], [], lw=2)
title = ax.text(0.5, 1.05, "", transform=ax.transAxes, ha="center", fontsize=14)

def init():
    ax.set_xlim(-10, 10)
    ax.set_ylim(-6, 6)
    return line, title

def update(frame):
    # Определяем, какую функцию рисовать (циклично)
    func_idx = (frame // 300) % len(funcs)
    sub_frame = frame % 300
    
    x_full, y_full, label, color = get_data(funcs[func_idx])
    
    # Динамически меняем границы осей под функцию
    ax.set_xlim(min(x_full), max(x_full))
    ax.set_ylim(min(y_full) - 1, max(y_full) + 1)
    
    line.set_data(x_full[:sub_frame], y_full[:sub_frame])
    line.set_color(color)
    title.set_text(label)
    title.set_color(color)
    
    return line, title

# Запуск
ani = FuncAnimation(fig, update, frames=len(funcs)*300, 
                    init_func=init, interval=10, blit=True)

plt.show()
