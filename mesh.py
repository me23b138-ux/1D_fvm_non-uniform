import numpy as np


def uniform_mesh(L, N):

    return np.linspace(
        0,
        L,
        N
    )


def adaptive_mesh(
        x,
        T,
        beta=1e-4
):

    N = len(x)

    # -------------------------------------
    # gradient monitor
    # -------------------------------------

    grad = np.zeros(N-1)

    for i in range(N-1):

        grad[i] = abs(

            (T[i+1] - T[i])

            /

            (x[i+1] - x[i])

        )

    # -------------------------------------
    # monitor function
    # -------------------------------------

    M = 1 + beta*grad

    # -------------------------------------
    # metric coordinate
    # -------------------------------------

    s = np.zeros(N)

    for i in range(1, N):

        ds = (

            M[i-1]

            *

            (x[i] - x[i-1])

        )

        s[i] = s[i-1] + ds

    # normalize

    s /= s[-1]

    # -------------------------------------
    # equally spaced metric coordinates
    # -------------------------------------

    s_uniform = np.linspace(
        0,
        1,
        N
    )

    # -------------------------------------
    # interpolate new mesh
    # -------------------------------------

    x_new = np.interp(
        s_uniform,
        s,
        x
    )

    return x_new