# Практика 8: визуализация в Streamlit
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import beta

st.title("Визуализация байесовского сжатия неопределенности")

# --- СТУДЕНТ ДОЛЖЕН НАПИСАТЬ КОД НИЖЕ ---
# 1. Создайте боковую панель (sidebar) с двумя ползунками (slider):
#    - Первый ползунок для параметра Alpha (от 1 до 500)
#    - Второй ползунок для параметра Beta (от 1 до 500)

alpha_val = 1  # Свяжите со слайдером
beta_val = 1   # Свяжите со слайдером

# Вычисление плотности распределения
x = np.linspace(0, 1, 500)
y = beta.pdf(x, alpha_val, beta_val)

# 2. Постройте график matplotlib и отобразите его на веб-странице через st.pyplot()
fig, ax = plt.subplots()
ax.plot(x, y, label=f"Beta({alpha_val}, {beta_val})")
ax.legend()

# st.pyplot(fig)
