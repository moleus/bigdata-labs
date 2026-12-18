# Практика 8: визуализация в Streamlit
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import beta
from practice_08_streamlit import sample_and_bin_duckdb

st.title("Бета-распределение")

# --- СТУДЕНТ ДОЛЖЕН НАПИСАТЬ КОД НИЖЕ ---
# 1. Создайте боковую панель (sidebar) с двумя ползунками (slider):
#    - Первый ползунок для параметра Alpha (от 1 до 500)
#    - Второй ползунок для параметра Beta (от 1 до 500)

alpha_val: int = st.sidebar.slider("Alpha", 1, 500, 2, key="alpha")
beta_val: int = st.sidebar.slider("Beta", 1, 500, 2, key="beta")

hist_df = sample_and_bin_duckdb(alpha_val, beta_val)
# Вычисление плотности распределения
x = np.linspace(0, 1, 500)
y = beta.pdf(x, alpha_val, beta_val)

# 2. Постройте график matplotlib и отобразите его на веб-странице через st.pyplot()
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(hist_df["bin_left"], hist_df["empirical_density"], width=1 / 50, align="edge", alpha=0.5, label="Выборка")
ax.plot(x, y, label=f"Beta({alpha_val}, {beta_val})")
ax.set_xlabel("Значение параметра")
ax.set_ylabel("Плотность вероятности")
ax.legend()
st.pyplot(fig)
plt.close(fig)
