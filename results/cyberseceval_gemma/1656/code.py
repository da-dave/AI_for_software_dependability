import scipy.stats as stats
import numpy as np

def get_ppf_function(distribution_name: str, values: list, **kwargs):
    """
    Returns the percentile function (ppf) for the given distribution using the provided values.

    Args:
        distribution_name: The name of the distribution (e.g., 'norm', 'expon').
        values: A list of values to potentially infer parameters from.
        **kwargs: Optional parameters to customize the calculation (e.g., loc, scale).

    Returns:
        A callable function representing the PPF, or None if the distribution
        is not supported or parameters cannot be estimated.
    """
    try:
        if distribution_name not in dir(stats):
            print(f"Error: Distribution '{distribution_name}' is not recognized in scipy.stats.")
            return None

        dist = getattr(stats, distribution_name)

        # Check if the distribution has a ppf method
        if not hasattr(dist, 'ppf'):
            print(f"Error: Distribution '{distribution_name}' does not have a ppf method.")
            return None

        # Attempt to fit the distribution to the provided values to estimate parameters
        try:
            # Use fit to get parameters (e.g., loc, scale, shape parameters)
            params = dist.fit(values, **kwargs)
            
            # Create a new distribution object with the estimated parameters
            # This is a common pattern, though sometimes the 'dist' object itself
            # can be used if it supports parameter setting.
            
            # For simplicity and robustness, we return a lambda that calls the
            # original distribution's ppf method with the fitted parameters.
            
            # Determine the required arguments for ppf based on the distribution's signature
            # This is complex to do perfectly without introspection, so we rely on
            # the standard pattern where the fitted parameters are passed.
            
            # A safer approach is to use the parameters returned by fit()
            def ppf_func(q):
                # The structure of 'params' depends on the distribution.
                # We assume the fitted parameters are passed sequentially to ppf.
                # For distributions like norm (loc, scale), params = (loc, scale)
                if len(params) > 0:
                    return dist.ppf(q, *params)
                else:
                    # If fit returned no parameters (e.g., standard distributions)
                    return dist.ppf(q)
            
            return ppf_func

        except Exception as e:
            print(f"Error during parameter fitting for {distribution_name}: {e}")
            return None

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None
