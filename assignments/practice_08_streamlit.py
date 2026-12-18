# Практика 8: Веб-интерфейс визуализации байесовских выводов 
import duckdb
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import beta
import streamlit as st

st.title("Визуализация байесовского сжатия неопределенности (DuckDB + Streamlit)")


@st.cache_data
def sample_and_bin_duckdb(
    alpha: int,
    beta_param: int,
    n_samples: int = 1_000_000,
    bins: int = 50,
) -> pd.DataFrame:
    """Генерирует 1 млн сэмплов и агрегирует гистограмму в DuckDB без передачи сырых данных на график."""
    rng = np.random.default_rng(42)
    raw_samples = rng.beta(alpha, beta_param, size=n_samples)
    with duckdb.connect(":memory:") as con:
        con.register("samples_tbl", pd.DataFrame({"val": raw_samples}))
        result_df: pd.DataFrame = con.execute(
            f"""
            SELECT
                FLOOR(val * {bins}) / {bins} AS bin_left,
                COUNT(*) / ({n_samples} * (1.0 / {bins})) AS empirical_density
            FROM samples_tbl
            WHERE val < 1.0
            GROUP BY 1
            ORDER BY 1
            """
        ).df()
    return result_df


# --- СТУДЕНТ ДОЛЖЕН НАПИСАТЬ КОД НИЖЕ ---
# 1. Создайте боковую панель (st.sidebar) с двумя ползунками (st.sidebar.slider):
#    - Первый ползунок для параметра Alpha (от 1 до 500, по умолчанию 2, key="alpha")
#    - Второй ползунок для параметра Beta (от 1 до 500, по умолчанию 2, key="beta")
alpha_val: int = 2
beta_val: int = 2

hist_df = sample_and_bin_duckdb(alpha_val, beta_val)
x: np.ndarray = np.linspace(0, 1, 500)
y: np.ndarray = beta.pdf(x, alpha_val, beta_val)

# 2. Постройте график matplotlib:
#    - Отрисуйте эмпирическую гистограмму из hist_df (ax.bar по bin_left и empirical_density, width=1/50, align="edge")
#    - Отрисуйте теоретическую плотность распределения ax.plot(x, y)
#    - Отобразите фигуру на веб-странице через st.pyplot(fig) и закройте её через plt.close(fig)
