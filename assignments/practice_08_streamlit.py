# Практика 8: Веб-интерфейс визуализации байесовских выводов 
import duckdb
import numpy as np
import pandas as pd
import streamlit as st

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
    with pd.option_context("mode.string_storage", "python"), duckdb.connect(":memory:") as con:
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
