def calculate_albedo(interval, **kwargs):
    """
    Calculates the albedo of a surface using shortwave radiation data.

    Args:
        interval (str): The time interval for the calculation (e.g., 'daily', 'monthly').
        **kwargs: Keyword arguments containing the necessary data,
                  including 'surface_shortwave_up_func' and 'surface_shortwave_down_func'.

    Returns:
        tuple: A tuple containing the calculated albedo (float) and its units (str).
    """
    if 'surface_shortwave_up_func' not in kwargs or 'surface_shortwave_down_func' not in kwargs or 'climatological_mean' not in kwargs:
        raise ValueError("Missing required functions or 'climatological_mean' in keyword arguments.")

    surface_shortwave_up = kwargs['surface_shortwave_up_func'](interval)
    surface_shortwave_down = kwargs['surface_shortwave_down_func'](interval)
    climatological_mean = kwargs['climatological_mean']

    # Albedo calculation: (Up + Down) / Mean
    albedo = (surface_shortwave_up + surface_shortwave_down) / climatological_mean

    # Unitization (assuming the input functions return values consistent with the mean)
    units = "unitless (ratio)"

    return albedo, units
