def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    n = len(matrix) #rows
    m = len(matrix[0]) #columns
    result = []
    if mode == 'row':
        for rows in matrix:
            mean = sum(rows) / len(rows)
            result.append(mean)
    
    if mode == 'column':
        for j in range(m):
            total = 0
            for i in range(n):
                total += matrix[i][j]
            result.append(total / n)

    return result