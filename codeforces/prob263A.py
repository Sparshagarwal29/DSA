# we need to create a beautiful martix meaning a matrix which has 1 at the centre of the matrix the size of the matrix is already been defined that is 5*5 so the distance between the only "1" present in the entire matrix and the centre is what we need to find




class soln:
    def Beautiful_matrix(self,arr()):
        for i in range(len(arr)):
            for j in range(len(arr[i])):
                if arr[i][j] == 1:
                    return abs(i-2) + abs(j-2)
        return 0 

    