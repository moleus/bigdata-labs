# Практика 5: Инкрементальное мультиноминальное распределение Дирихле
# Цель: реализовать сопряженное байесовское обновление, оценить убывание 
# эпистемической неопределенности и проверить поведение модели при Concept Drift.

import numpy as np

TRUE_PROPORTIONS: list[float] = [0.60, 0.25, 0.10, 0.04, 0.01]
DRIFT_PROPORTIONS: list[float] = [0.20, 0.20, 0.30, 0.20, 0.10]  # Сдвиг распределения (авария)
CATEGORIES: list[str] = ["INFO", "WARN", "ERROR", "CRITICAL", "FATAL"]

# Уменьшили размер чанка до 100, чтобы на ранних шагах была видна роль 
# байесовской регуляризации (априора) для редкого класса FATAL (p = 0.01)
CHUNK_SIZE: int = 100
STEPS: int = 50
DRIFT_STEP: int = 30  # Момент начала сбоя в системе

# Априорные параметры распределения Дирихле (выступают в роли байесовского регуляризатора)
alpha_prior = np.ones(len(CATEGORIES), dtype=np.float64)
alpha_vector = alpha_prior.copy()
alpha_decay = alpha_prior.copy()
decay = 0.9
rng = np.random.default_rng(42)

print("Запуск многомерного байесовского анализа потока событий...")
for step in range(STEPS):
    # Имитация нестационарного потока: после 30-го шага резко растет доля критических ошибок
    current_probs = DRIFT_PROPORTIONS if step >= DRIFT_STEP else TRUE_PROPORTIONS
    chunk_data = rng.choice(CATEGORIES, size=CHUNK_SIZE, p=current_probs)
    
    # --- СТУДЕНТ ДОЛЖЕН НАПИСАТЬ КОД НИЖЕ ---
    
    # 1. Векторизованно (без циклов for по элементам) посчитайте количество 
    #    встреченных событий каждой категории в `chunk_data` в строго заданном порядке `CATEGORIES`.
    #    (Подсказка: обратите внимание, что редкие категории вроде FATAL могут вообще не встретиться в батче!)
    counts = np.count_nonzero(chunk_data[:, None] == CATEGORIES, axis=0)
    
    # 2. Обновите апостериорный вектор параметров alpha_vector (сопряженное обновление).
    alpha_vector += counts
    alpha_decay = alpha_prior + decay * (alpha_decay - alpha_prior) + counts
    
    # 3. Рассчитайте ожидаемые пропорции категорий (математическое ожидание Дирихле): E[p_k]
    alpha_0 = alpha_vector.sum()
    alpha_0_decay = alpha_decay.sum()
    expected_probs = alpha_vector / alpha_0
    expected_probs_decay = alpha_decay / alpha_0_decay
    
    # 4. Рассчитайте эпистемическую неопределенность (стандартное отклонение оценки) для каждой категории:
    #    std(p_k) = sqrt( (alpha_k * (alpha_0 - alpha_k)) / (alpha_0^2 * (alpha_0 + 1)) ), где alpha_0 = sum(alpha)
    uncertainty_std = np.sqrt(expected_probs * (1 - expected_probs) / (alpha_0 + 1))
    uncertainty_std_decay = np.sqrt(expected_probs_decay * (1 - expected_probs_decay) / (alpha_0_decay + 1))
    
    # Вывод контрольных точек (шаг 1 - холодный старт, шаг 30 - до дрейфа, шаг 50 - после дрейфа)
    if (step + 1) in (1, 30, 50):
        print(f"\n--- Шаг {step + 1} (Всего событий: {(step + 1) * CHUNK_SIZE}) ---")
        # Выведите в удобном виде: Категория | Истинная доля | Оценка E[p] | Неопределенность (±std)
        print(f"{'Категория':<10} | {'Истинная доля':>13} | {'Без забывания':>19} | {'С забыванием':>19}")
        for i, category in enumerate(CATEGORIES):
            baseline = f"{expected_probs[i]:.2%} ± {uncertainty_std[i]:.2%}"
            adapted = f"{expected_probs_decay[i]:.2%} ± {uncertainty_std_decay[i]:.2%}"
            print(f"{category:<10} | {current_probs[i]:>13.2%} | {baseline:>19} | {adapted:>19}")

# ==============================================================================
# ВОПРОС ДЛЯ ИССЛЕДОВАНИЯ:
# Посмотрите на вывод на Шаге 50: почему модель так медленно реагирует на сбой, 
# начавшийся на 30-м шаге? Модифицируйте шаг 2 так, чтобы при обновлении alpha_vector 
# старые наблюдения забывались с коэффициентом decay = 0.9 (при этом априорный вектор 
# np.ones(...) не должен вымываться в ноль!).
# ==============================================================================
