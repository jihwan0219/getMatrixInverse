import time

#행렬 출력
def printMatrix(matrix):
    for row in matrix:
        for val in row:
            print("{:7.3f}".format(val), end=" ")
        print()
    print()

#전치행렬 구하기
def transposeMatrix(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]

#소행렬 구하기
def getMatrixMinor(m, i, j):
    return [row[:j] + row[j+1:] for row in (m[:i] + m[i+1:])]

#행렬식 구하기
def getMatrixDeterminant(m):
    if len(m) == 1:
        return m[0][0]
    if len(m) == 2:
        return m[0][0]*m[1][1] - m[0][1]*m[1][0]

    determinant = 0
    for c in range(len(m)):
        determinant += ((-1)**c) * m[0][c] * getMatrixDeterminant(getMatrixMinor(m, 0, c))
    return determinant

#행렬식으로 역행렬 구하기
def getMatrixInverse_byDeterminant(m):
    determinant = getMatrixDeterminant(m)
    if abs(determinant) <1e-10:
        print("오류: 행렬식이 0이므로 역행렬이 존재하지 않음")
        return None

    cofactors = []
    for r in range(len(m)):
        cofactorRow = []
        for c in range(len(m)):
            minor = getMatrixMinor(m, r, c)
            cofactorRow.append(((-1)**(r+c)) * getMatrixDeterminant(minor))
        cofactors.append(cofactorRow)

    cofactors = transposeMatrix(cofactors)
    for r in range(len(cofactors)):
        for c in range(len(cofactors)):
            cofactors[r][c] = cofactors[r][c] / determinant
    return cofactors

#가우스 조던으로 역행렬 구하기
def getMatrixInverse_byGaussJordan(m):
    #확대행렬 만들기
    for i in range(len(m)):
        for j in range(len(m)):
            if i==j:
                m[i].append(1.0)
            else:
                m[i].append(0.0)

    for i in range(n):
        # 피봇이 0이면 아래 행과 교환
        if m[i][i] == 0:
            for j in range(i + 1, n):
                if m[j][i] != 0:
                    m[i], m[j] = m[j], m[i]
                    break
            else:
                print("오류: 피봇이 0이므로 역행렬이 존재하지 않음")
                return None

        # 피봇을 1로 만들기
        pivot = m[i][i]
        for k in range(2 * n):
            m[i][k] /= pivot

        # 다른 행의 해당 열 0으로 만들기
        for j in range(n):
            if j != i:
                ratio = m[j][i]
                for k in range(2 * n):
                    m[j][k] -= ratio * m[i][k]
        # 역행렬 추출
    inverse = [row[n:] for row in m]
    return inverse


n = int(input("정방행렬의 크기를 입력해주세요: "))
print("각 행을 공백으로 구분하여 한 줄씩 입력해주세요.")
mat = []
for i in range(n):
    while True:
        try:
            row = input(f"행 {i+1}: ").split()
            row = [float(x) for x in row]

            if len(row) != n:
                print(f"{n}개의 숫자를 입력해야 합니다. 다시 입력해주세요.")
                continue

            mat.append(row)
            break

        except ValueError:
            print("숫자만 입력 가능합니다. 다시 입력해주세요.")



start_det = time.time()
inverse_det = getMatrixInverse_byDeterminant([row[:] for row in mat])
end_det = time.time()

start_gj = time.time()
inverse_gj = getMatrixInverse_byGaussJordan([row[:] for row in mat])
end_gj = time.time()


print("\n실행 시간 비교")
print(f"행렬식 방법: {end_det - start_det:.9f}초")
print(f"가우스-조던 방법: {end_gj - start_gj:.9f}초")

if inverse_det is None or inverse_gj is None:
    print("\n역행렬이 존재하지 않아 결과를 출력할 수 없습니다.")
else:
    print("\n 행렬식으로 구한 역행렬: ")
    printMatrix(inverse_det)
    print("\n 가우스-조던으로 구한 역행렬: ")
    printMatrix(inverse_gj)


    isSame = True
    for i in range(n):
        for j in range(n):
            if abs(inverse_det[i][j] - inverse_gj[i][j]) > 1e-10:
                isSame = False
                break
        if not isSame:
            break

    if isSame:
        print("두 방법으로 계산한 역행렬이 동일합니다.")
    else:
        print("두 방법으로 계산한 역행렬이 다릅니다.")


