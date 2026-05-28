import numpy as np


def assemble_coefficients(
        geo,
        k_func,
        S_func
):

    N = geo["N"]

    x = geo["x"]

    aW = np.zeros(N)

    aE = np.zeros(N)

    aP = np.zeros(N)

    Su = np.zeros(N)

    # =========================================
    # interior nodes
    # =========================================

    for i in range(1, N-1):

        dx_w = geo["dx_w"][i]

        dx_e = geo["dx_e"][i]

        dx_cv = geo["dx_cv"][i]

        # -------------------------------------
        # face locations
        # -------------------------------------

        x_w = 0.5 * (
            x[i]
            +
            x[i-1]
        )

        x_e = 0.5 * (
            x[i]
            +
            x[i+1]
        )

        # -------------------------------------
        # conductivity at faces
        # -------------------------------------

        k_w = k_func(x_w)

        k_e = k_func(x_e)

        # -------------------------------------
        # coefficients
        # -------------------------------------

        aW[i] = k_w / dx_w

        aE[i] = k_e / dx_e

        aP[i] = aW[i] + aE[i]

        # -------------------------------------
        # source
        # -------------------------------------

        S = S_func(x[i])

        Su[i] = S * dx_cv

    return (

        aW,
        aE,
        aP,
        Su
    )