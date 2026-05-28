import numpy as np

from scipy.linalg import solve_banded


def sparse_banded_solver(
        geo,
        aW,
        aE,
        aP,
        Su,
        T_left,
        T_right
):

    N = geo["N"]

    # -------------------------------------
    # diagonals
    # -------------------------------------

    lower = np.zeros(N-1)

    diag = np.zeros(N)

    upper = np.zeros(N-1)

    b = Su.copy()

    # -------------------------------------
    # interior nodes
    # -------------------------------------

    for i in range(1, N-1):

        lower[i-1] = -aW[i]

        diag[i] = aP[i]

        upper[i] = -aE[i]

    # -------------------------------------
    # left BC
    # -------------------------------------

    diag[0] = 1.0

    b[0] = T_left

    # -------------------------------------
    # right BC
    # -------------------------------------

    diag[-1] = 1.0

    b[-1] = T_right

    # -------------------------------------
    # banded storage
    # -------------------------------------

    ab = np.zeros((3, N))

    # upper diagonal

    ab[0,1:] = upper

    # main diagonal

    ab[1,:] = diag

    # lower diagonal

    ab[2,:-1] = lower

    # -------------------------------------
    # solve
    # -------------------------------------

    T = solve_banded(
        (1,1),
        ab,
        b
    )

    return T