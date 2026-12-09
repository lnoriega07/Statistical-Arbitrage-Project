import numpy as np
import pandas as pd
import statsmodels.api as sm

def regression_experiment(size, n_runs, rng, walks):
    """Return the results for the linear regression of two random walks of size repeated n_runs times"""
    p_vals = np.empty(n_runs)
    t_vals = np.empty(n_runs)
    rsq_vals = np.empty(n_runs)

    for i in range(n_runs):
        x = rng.normal(loc=0, scale=1, size=size)
        y = rng.normal(loc=0, scale=1, size=size)
        if walks==True:
            x = np.cumsum(x)
            y = np.cumsum(y)

        model = sm.OLS(y, sm.add_constant(x)).fit()

        p_vals[i] = model.pvalues[1]
        t_vals[i] = model.tvalues[1]
        rsq_vals[i] = model.rsquared

    return pd.DataFrame({"pval": p_vals, "tval": t_vals, "r2": rsq_vals})