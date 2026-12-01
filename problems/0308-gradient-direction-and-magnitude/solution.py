import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    mag = np.linalg.norm(gradient)
    if mag > 0:
        dir = []
        for i in range(len(gradient)):
            dir.append(gradient[i]/mag)
        des_dir = []
        for j in range(len(gradient)):
            des_dir.append(-1 * dir[j])
    
    else:
        dir = [0.0] * len(gradient)
        des_dir = [0.0] * len(gradient)

    return {
        'magnitude': mag,
        'direction': dir,
        'descent_direction': des_dir
    }
