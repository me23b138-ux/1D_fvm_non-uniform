import matplotlib.pyplot as plt


def print_results(x, T):

    print("\nResults\n")

    print(
        f"{'Node':<10}"
        f"{'x':<15}"
        f"{'T':<15}"
        f"{'dx_next':<15}"
    )

    print("-"*55)

    N = len(x)

    for i in range(N):

        # spacing to next node

        if i < N-1:

            dx = x[i+1] - x[i]

        else:

            dx = 0.0

        print(

            f"{i:<10}"

            f"{x[i]:<15.6f}"

            f"{T[i]:<15.6f}"

            f"{dx:<15.6f}"

        )


def plot_temperature(x, T):

    plt.figure(figsize=(8,5))

    plt.plot(
        x,
        T,
        '-o'
    )

    plt.xlabel("x")

    plt.ylabel("Temperature")

    plt.title(
        "1D Heat Conduction"
    )

    plt.grid()

    plt.show()