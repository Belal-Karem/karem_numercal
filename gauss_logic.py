class GaussResult:
    def __init__(self, x1=None, x2=None, x3=None, steps=None, error=None):
        self.x1 = x1
        self.x2 = x2
        self.x3 = x3
        self.steps = steps if steps else []
        self.error = error

    @classmethod
    def success(cls, x1, x2, x3, steps):
        return cls(x1, x2, x3, steps, None)

    @classmethod
    def error(cls, error):
        return cls(None, None, None, [], error)


class GaussSolver:
    eps = 1e-9

    @staticmethod
    def matrix_to_string(m):
        result = ""
        for row in m:
            result += "[ " + " , ".join(f"{e:.4f}" for e in row) + " ]\n"
        return result

    @staticmethod
    def is_valid_matrix(m):
        if len(m) != 3:
            return False
        for row in m:
            if len(row) != 4:
                return False
            for val in row:
                if val is None or val != val:  # NaN check
                    return False
        return True

    # ===============================
    # Pivot
    # ===============================
    @staticmethod
    def pivot(a, i, steps):
        max_row = i

        for k in range(i + 1, 3):
            if abs(a[k][i]) > abs(a[max_row][i]):
                max_row = k

        if abs(a[max_row][i]) < GaussSolver.eps:
            raise Exception("Singular Matrix")

        if max_row != i:
            a[i], a[max_row] = a[max_row], a[i]
            steps.append(f"Swap R{i+1} with R{max_row+1}")
            steps.append(GaussSolver.matrix_to_string(a))

    # ===============================
    # GAUSS
    # ===============================
    @staticmethod
    def solve(matrix):
        try:
            if not GaussSolver.is_valid_matrix(matrix):
                return GaussResult.error("Invalid input")

            a = [row[:] for row in matrix]
            steps = []

            steps.append("Initial Matrix:")
            steps.append(GaussSolver.matrix_to_string(a))

            # Step 1
            GaussSolver.pivot(a, 0, steps)

            m21 = a[1][0] / a[0][0]
            m31 = a[2][0] / a[0][0]

            steps.append(f"m21 = {a[1][0]} / {a[0][0]} = {m21}")
            steps.append(f"m31 = {a[2][0]} / {a[0][0]} = {m31}")

            for j in range(4):
                a[1][j] -= m21 * a[0][j]
            steps.append("R2 = R2 - m21 * R1")
            steps.append(GaussSolver.matrix_to_string(a))

            for j in range(4):
                a[2][j] -= m31 * a[0][j]
            steps.append("R3 = R3 - m31 * R1")
            steps.append(GaussSolver.matrix_to_string(a))

            # Step 2
            GaussSolver.pivot(a, 1, steps)

            m32 = a[2][1] / a[1][1]
            steps.append(f"m32 = {a[2][1]} / {a[1][1]} = {m32}")

            for j in range(4):
                a[2][j] -= m32 * a[1][j]

            steps.append("R3 = R3 - m32 * R2")
            steps.append(GaussSolver.matrix_to_string(a))

            # Back substitution
            x3 = a[2][3] / a[2][2]
            steps.append(f"x3 = {a[2][3]} / {a[2][2]} = {x3}")

            x2 = (a[1][3] - a[1][2] * x3) / a[1][1]
            steps.append(f"x2 = ({a[1][3]} - {a[1][2]}*{x3}) / {a[1][1]} = {x2}")

            x1 = (a[0][3] - a[0][1] * x2 - a[0][2] * x3) / a[0][0]
            steps.append(f"x1 = ({a[0][3]} - {a[0][1]}*{x2} - {a[0][2]}*{x3}) / {a[0][0]} = {x1}")

            return GaussResult.success(x1, x2, x3, steps)

        except Exception as e:
            return GaussResult.error(str(e))

    # ===============================
    # LU
    # ===============================
    @staticmethod
    def solve_lu(matrix):
        try:
            if not GaussSolver.is_valid_matrix(matrix):
                return GaussResult.error("Invalid input")

            a = [row[:] for row in matrix]
            steps = []

            b = [a[0][3], a[1][3], a[2][3]]

            m21 = a[1][0] / a[0][0]
            m31 = a[2][0] / a[0][0]

            steps.append(f"m21 = {m21} , m31 = {m31}")

            for j in range(4):
                a[1][j] -= m21 * a[0][j]
                a[2][j] -= m31 * a[0][j]

            m32 = a[2][1] / a[1][1]
            steps.append(f"m32 = {m32}")

            for j in range(4):
                a[2][j] -= m32 * a[1][j]

            L = [
                [1, 0, 0],
                [m21, 1, 0],
                [m31, m32, 1],
            ]

            U = [
                [a[0][0], a[0][1], a[0][2]],
                [0, a[1][1], a[1][2]],
                [0, 0, a[2][2]],
            ]

            steps.append("L Matrix:")
            steps.append(GaussSolver.matrix_to_string(L))

            steps.append("U Matrix:")
            steps.append(GaussSolver.matrix_to_string(U))

            # Forward substitution
            c1 = b[0]
            steps.append(f"c1 = {c1}")

            c2 = b[1] - m21 * c1
            steps.append(f"c2 = {b[1]} - {m21}*{c1} = {c2}")

            c3 = b[2] - (m31 * c1 + m32 * c2)
            steps.append(f"c3 = {b[2]} - ({m31}*{c1} + {m32}*{c2}) = {c3}")

            # Backward
            x3 = c3 / U[2][2]
            steps.append(f"x3 = {c3} / {U[2][2]} = {x3}")

            x2 = (c2 - U[1][2] * x3) / U[1][1]
            steps.append(f"x2 = ({c2} - {U[1][2]}*{x3}) / {U[1][1]} = {x2}")

            x1 = (c1 - U[0][1] * x2 - U[0][2] * x3) / U[0][0]
            steps.append(f"x1 = ({c1} - {U[0][1]}*{x2} - {U[0][2]}*{x3}) / {U[0][0]} = {x1}")

            return GaussResult.success(x1, x2, x3, steps)

        except Exception as e:
            return GaussResult.error(str(e))

    # ===============================
    # CRAMER
    # ===============================
    @staticmethod
    def solve_cramer(a):
        try:
            if not GaussSolver.is_valid_matrix(a):
                return GaussResult.error("Invalid input")

            steps = []

            def det3(m):
                return (
                    m[0][0] * (m[1][1]*m[2][2] - m[1][2]*m[2][1])
                    - m[0][1] * (m[1][0]*m[2][2] - m[1][2]*m[2][0])
                    + m[0][2] * (m[1][0]*m[2][1] - m[1][1]*m[2][0])
                )

            A = [
                [a[0][0], a[0][1], a[0][2]],
                [a[1][0], a[1][1], a[1][2]],
                [a[2][0], a[2][1], a[2][2]],
            ]

            detA = det3(A)
            steps.append(f"det(A) = {detA}")

            if abs(detA) < GaussSolver.eps:
                raise Exception("No unique solution")

            results = []

            for i in range(3):
                temp = [row[:] for row in A]
                for j in range(3):
                    temp[j][i] = a[j][3]

                steps.append(f"Matrix A{i+1}:")
                steps.append(GaussSolver.matrix_to_string(temp))

                detAi = det3(temp)
                steps.append(f"det(A{i+1}) = {detAi}")

                xi = detAi / detA
                steps.append(f"x{i+1} = {detAi} / {detA} = {xi}")
                results.append(xi)

            return GaussResult.success(results[0], results[1], results[2], steps)

        except Exception as e:
            return GaussResult.error(str(e))