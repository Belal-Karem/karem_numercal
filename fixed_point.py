import math

import sympy as sp

def f(x_val, func_str):
    x = sp.symbols('x')
    expr = sp.sympify(func_str)   # يحول النص لدالة رياضية
    return float(expr.subs(x, x_val))

def fixed_point(func_str, x0, eps):
    data = []
    iter_count = 0

    xi = x0
    error = 0

    while True:
        xi_plus1 = f(xi, func_str)

        if xi_plus1 != 0:
            error = abs((xi_plus1 - xi) / xi_plus1) * 100
        else:
            error = 0

        data.append({
            "iter": iter_count,
            "xi": xi,
            "xi+1": xi_plus1,
            "error": error
        })

        if error <= eps:
            break

        xi = xi_plus1
        iter_count += 1

    return xi_plus1, data