import numpy as np


# =====================================================
# Build function from user expression
# =====================================================

def create_function(expression):

    def f(x):

        return eval(

            expression,

            {
                "np": np,
                "x": x
            }
        )

    return f