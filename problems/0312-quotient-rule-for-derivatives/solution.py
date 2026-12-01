import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    g_x = 0
    dg_x = 0
    n = (len(g_coeffs) - 1)
    for i in range(len(g_coeffs)):
        g_x += g_coeffs[i] * (x ** n)
        if n > 0:
            dg_x += g_coeffs[i] * n * (x ** (n - 1))
        n -= 1

    h_x = 0
    dh_x = 0
    m = len(h_coeffs) - 1
    for j in range(len(h_coeffs)):
        h_x += h_coeffs[j] * (x ** m)
        if m > 0:
            dh_x += h_coeffs[j] * m * (x ** (m - 1))
        m -= 1

    df_x = ((h_x * dg_x) - (g_x * dh_x)) / (h_x ** 2)

    return df_x
    
