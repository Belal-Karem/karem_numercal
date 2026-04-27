import math

import sympy as sp

def f(x_val, func_str):
    x = sp.symbols('x')
    expr = sp.sympify(func_str)   # يحول النص لدالة رياضية
    return float(expr.subs(x, x_val))

def secant(func_str, x_minus1, x0, eps):
    data = []
    iter_count = 0

    xi = x0
    xi_minus1 = x_minus1
    error = 0

    while True:
        xi_plus1 = xi - ((f(xi, func_str) * (xi_minus1 - xi)) / (f(xi_minus1, func_str) - f(xi, func_str)))

        if xi_plus1 != 0:
            error = abs((xi_plus1 - xi) / xi_plus1) * 100
        else:
            error = 0

        fx_i = f(xi, func_str)

        data.append({
            "iter": iter_count,
            "xi-1": xi_minus1,
            "xi": xi,
            "f_xi": fx_i,
            "xi+1": xi_plus1,
            "error": error
        })

        if error <= eps:
            break

        xi_minus1 = xi
        xi = xi_plus1
        iter_count += 1

    return xi_plus1, data