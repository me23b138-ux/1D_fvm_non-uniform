import numpy as np


def create_geometry(x):

    N = len(x)

    L = x[-1] - x[0]

    # -------------------------------------
    # west/east spacing
    # -------------------------------------

    dx_w = np.zeros(N)

    dx_e = np.zeros(N)

    for i in range(1, N):

        dx_w[i] = x[i] - x[i-1]

    for i in range(0, N-1):

        dx_e[i] = x[i+1] - x[i]

    # -------------------------------------
    # control volume widths
    # -------------------------------------

    dx_cv = np.zeros(N)

    for i in range(1, N-1):

        dx_cv[i] = 0.5 * (

            dx_w[i]

            +

            dx_e[i]

        )

    dx_cv[0] = 0.5 * dx_e[0]

    dx_cv[-1] = 0.5 * dx_w[-1]

    return {

        "L": L,

        "N": N,

        "x": x,

        "dx_w": dx_w,

        "dx_e": dx_e,

        "dx_cv": dx_cv
    }