def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    mat = []
    if len(a[0]) != len(b):
        return -1

    else:
      for i in range(len(a)):
        row = []
        for j in range(len(b[0])):
            prod = 0
            for k in range(len(b)):
                prod += a[i][k] * b[k][j]
            row.append(prod)

        mat.append(row)
      return mat
