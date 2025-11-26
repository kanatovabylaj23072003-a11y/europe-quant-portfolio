def rate_hike_shock(return_series):
    # Условный сценарий ужесточения политики
    return return_series.mean() * 0.92

def recession_shock(return_series):
    # Условный сценарий рецессии
    return return_series.mean() * 0.85

def energy_shock(return_series):
    # Условный энергошок для Европы
    return return_series.mean() * 0.95

