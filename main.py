a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = list(map(int, input().split()))
d = list(map(int, input().split()))
e = list(map(int, input().split()))

matrix = [a, b, c, d, e]
center = [2,2]
step_count = 0

for row in range(len(matrix)):
    for col in range(len(matrix[row])):
        if matrix[row][col] == 1:
            one_loc = [col, row] 
            if one_loc == center:
                break
            if(one_loc[1] > 2):
                while one_loc[1] != 2:
                    one_loc[1] -= 1
                    step_count+=1
            if(one_loc[1] < 2):
                while one_loc[1] != 2:
                    one_loc[1] += 1
                    step_count+=1
            if(one_loc[0] > 2):
                while one_loc[0] != 2:
                    one_loc[0] -= 1
                    step_count+=1
            if(one_loc[0] < 2):
                while one_loc[0] != 2:
                    one_loc[0] += 1
                    step_count+=1
print(step_count)



