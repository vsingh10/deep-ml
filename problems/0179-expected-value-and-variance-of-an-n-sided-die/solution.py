def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # Your code here
    prob = 1 / n 
    E_x = (n+1)/2
    E_xx = ((n+1)*(2*n + 1)) / 6
    var = E_xx - (E_x ** 2)

    return (E_x, var)