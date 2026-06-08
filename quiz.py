def reverse_list(l):
    if len(l) == 0:
        return

    loop = int(len(l)/2)
    for i in range(loop):
        temp = l[i]
        l[i] = l[len(l)-1-i]
        l[len(l)-1-i] = temp
    
    return 





def solve_sudoku(matrix):

    for i in range(9):
        for j in range(9):
            if matrix[i][j] == 0:
                for num in range(1,10):
                    matrix[i][j] = num
                    if checkValid(matrix, i, j):
                        if solve_sudoku(matrix):
                            return True
                        else:
                            matrix[i][j] = 0
                    else:
                        matrix[i][j] = 0

                # in this case, pretty sure matrix[i][j] == 0 and loop is end we can not find right nummer
                return False
                    
    # matrix without 0 just return back
    return True

def checkValid(matrix, i, j):

    # save the center index in List
    listCenterIndex = [1,4,7]

    centerIndexI = -1
    centerIndexJ = -1
    if i in listCenterIndex:
        centerIndexI = i
    elif i-1 in listCenterIndex:
        centerIndexI = i-1
    else:
        centerIndexI = i+1

    if j in listCenterIndex:
        centerIndexJ = j
    elif j-1 in listCenterIndex:
        centerIndexJ = j-1
    else:
        centerIndexJ = j+1  
    # get the center number i and j

    temprow = []
    tempcolumn = []

    # check row and column
    for index in range(9):
        if matrix[i][index] != 0:

            if matrix[i][index] in temprow:
                return False
            else:
                temprow.append(matrix[i][index])

        if matrix[index][j] != 0:  
            if matrix[index][j] in tempcolumn:
                return False
            else:
                tempcolumn.append(matrix[index][j])     
    temp3_3 = []
    # check 3*3 matrix
    for indexi in range(centerIndexI-1, centerIndexI+2):             
        for indexj in range(centerIndexJ-1, centerIndexJ+2):
            if matrix[indexi][indexj] != 0:
                if matrix[indexi][indexj] in temp3_3:
                    return False
                else:
                    temp3_3.append(matrix[indexi][indexj])

    return True

