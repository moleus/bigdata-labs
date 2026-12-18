# Практика 7: Оркестрация DataOps пайплайнов в Prefect
from prefect import flow, task
import polars as pl
from scipy.stats import ks_2samp


@task
def extract_reference() -> pl.DataFrame:
    return pl.DataFrame({"metric": [1.2, 1.4, 1.3, 1.5, 1.25, 1.35, 1.28, 1.42]})


@task
def extract_current() -> pl.DataFrame:
    return pl.DataFrame({"metric": [1.2, 1.5, None, 1.3, 5.8, 6.1, 5.9, 6.2]})


@task
def validate_quality(ref_df: pl.DataFrame, cur_df: pl.DataFrame) -> pl.DataFrame:
    # --- СТУДЕНТ ДОЛЖЕН НАПИСАТЬ КОД НИЖЕ ---
    # 1. Проверьте наличие пропусков (null) в колонке 'metric' датафрейма cur_df.
    #    Если пропуски есть, вызовите ValueError.
    if cur_df["metric"].null_count() > 0:
        raise ValueError("В колонке metric обнаружены пропуски.")
    # 2. Выполните двухвыборочный тест Колмогорова-Смирнова (ks_2samp) между
    #    ref_df["metric"] и cur_df["metric"]. Если p-value < 0.05 (обнаружен Data Drift),
    #    вызовите ValueError.
    result = ks_2samp(ref_df["metric"].to_numpy(), cur_df["metric"].to_numpy())
    if result.pvalue < 0.05:
        raise ValueError(f"Обнаружен Data Drift: p-value = {result.pvalue:.5f}")
    return cur_df


@flow(name="academic_pipeline")
def run_pipeline() -> None:
    ref_df = extract_reference()
    cur_df = extract_current()
    validate_quality(ref_df, cur_df)
    print("Пайплайн выполнен успешно.")


if __name__ == "__main__":
    try:
        run_pipeline()
    except ValueError as error:
        print(f"Пайплайн остановлен: {error}")
