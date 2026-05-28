import numpy as np

from geometry import create_geometry

from mesh import (
    uniform_mesh,
    adaptive_mesh
)

from coefficients import (
    assemble_coefficients
)

from solver import (
    sparse_banded_solver
)

from postprocess import (
    print_results,
    plot_temperature
)

from physics import (
    create_function
)


# =====================================================
# USER INPUTS
# =====================================================

L = float(
    input("Length: ")
)

N = int(
    input("Nodes: ")
)

k_expression = input(
    "Enter k(x): "
)

S_expression = input(
    "Enter S(x): "
)

T_left = float(
    input("Left temperature: ")
)

T_right = float(
    input("Right temperature: ")
)

# =====================================================
# CREATE FUNCTIONS
# =====================================================

k_func = create_function(
    k_expression
)

S_func = create_function(
    S_expression
)

# =====================================================
# INITIAL MESH
# =====================================================

x = uniform_mesh(
    L,
    N
)

# =====================================================
# ADAPTIVE MESH PARAMETERS
# =====================================================

beta = 1e-6

mesh_tol = 1e-5

max_adapt_iter = 100

# =====================================================
# ADAPTIVE LOOP
# =====================================================

for adapt_iter in range(
        max_adapt_iter
):

    print(
        f"\nAdaptive Iteration = {adapt_iter+1}"
    )

    # ---------------------------------------------
    # geometry
    # ---------------------------------------------

    geo = create_geometry(x)

    # ---------------------------------------------
    # coefficients
    # ---------------------------------------------

    (
        aW,
        aE,
        aP,
        Su
    ) = assemble_coefficients(

        geo,

        k_func,

        S_func
    )

    # ---------------------------------------------
    # solve
    # ---------------------------------------------

    T = sparse_banded_solver(

        geo,

        aW,
        aE,
        aP,
        Su,

        T_left,
        T_right
    )

    # ---------------------------------------------
    # adaptive mesh
    # ---------------------------------------------

    x_new = adaptive_mesh(
        x,
        T,
        beta
    )

    # ---------------------------------------------
    # stopping criterion
    # ---------------------------------------------

    mesh_error = np.max(
        np.abs(
            x_new - x
        )
    )

    print(
        f"Mesh Error = {mesh_error:.6e}"
    )

    if mesh_error < mesh_tol:

        print(
            "\nAdaptive mesh converged"
        )

        break

    # update mesh

    x = x_new.copy()

# =====================================================
# RESULTS
# =====================================================

print_results(
    x,
    T
)

plot_temperature(
    x,
    T
)