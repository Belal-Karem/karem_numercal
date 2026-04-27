import math

import sympy as sp

def f(x_val, func_str):
    x = sp.symbols('x')
    expr = sp.sympify(func_str)   # يحول النص لدالة رياضية
    return float(expr.subs(x, x_val))

def false_position(func_str, xl, xu, eps):
    data = []
    iter_count = 0
    xr = 0
    xr_old = 0

    while True:
        xr_old = xr
        xr = (xl + xu) / 2

        error = abs((xr - xr_old) / xr) * 100 if xr != 0 else 0

        fx_l = f(xl, func_str)
        fx_u = f(xu, func_str)
        fx_r = f(xr, func_str)

        data.append({
            "iter": iter_count,
            "xl": xl,
            "f_xl": fx_l,
            "xu": xu,
            "f_xu": fx_u,
            "xr": xr,
            "f_xr": fx_r,
            "error": error
        })

        if fx_l * fx_r > 0:
            xl = xr
        else:
            xu = xr

        iter_count += 1

        if error <= eps:
            break

    return xr, data