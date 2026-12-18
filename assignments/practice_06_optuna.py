# Практика 6: Байесовская оптимизация параметров в Optuna
import optuna

def heavy_academic_function(
    x: float,
    y: float,
    lr: float,
    noise_1: float = 0.0,
    noise_2: float = 0.0,
) -> float:
    """
    Имитация ресурсоемкой функции с низкой эффективной размерностью (d_e = 3, d = 5):
    - x, y: координаты оптимума (3.14, 2.71)
    - lr: чувствительный параметр в логарифмической шкале (оптимум ~ 1e-3)
    - noise_1, noise_2: неинформативные гиперпараметры (проклятие размерности)
    """
    penalty_lr = (lr - 1e-3) ** 2 * 1e5
    penalty_noise = 0.01 * (noise_1**2 + noise_2**2)
    return (x - 3.14) ** 2 + (y - 2.71) ** 2 + penalty_lr + penalty_noise


# --- СТУДЕНТ ДОЛЖЕН НАПИСАТЬ КОД НИЖЕ ---
# Обязательно указываем тип optuna.Trial для корректной верификации mypy
def objective(trial: optuna.Trial) -> float:
    # 1. Настройте непрерывное пространство поиска float для x и y от -10.0 до 10.0
    x: float = trial.suggest_float("x", -10.0, 10.0)
    y: float = trial.suggest_float("y", -10.0, 10.0)
    # 2. Настройте lr в логарифмической шкале (log=True) от 1e-5 до 1e-1
    lr: float = trial.suggest_float("lr", 1e-5, 1e-1, log=True)
    # 3. Добавьте две шумовые координаты noise_1, noise_2 от -10.0 до 10.0
    noise_1: float = trial.suggest_float("noise_1", -10.0, 10.0)
    noise_2: float = trial.suggest_float("noise_2", -10.0, 10.0)

    return heavy_academic_function(x, y, lr, noise_1, noise_2)


def run_optimization(n_trials: int = 30, seed: int = 42) -> optuna.Study:
    # Явно задаем TPESampler с малым числом стартовых случайных шагов (n_startup_trials=8),
    # чтобы алгоритм успел перейти к моделированию l(x)/g(x) в рамках малого бюджета.
    sampler = optuna.samplers.TPESampler(n_startup_trials=8, seed=seed)
    study: optuna.Study = optuna.create_study(direction="minimize", sampler=sampler)
    
    # Запустите оптимизацию study.optimize на n_trials итераций.
    study.optimize(objective, n_trials=n_trials)
    return study


if __name__ == "__main__":
    optuna.logging.set_verbosity(optuna.logging.WARNING)
    result_study = run_optimization(n_trials=30)
    print(f"Лучшее значение: {result_study.best_value:.5f}")
    print(f"Лучшие параметры: {result_study.best_params}")

