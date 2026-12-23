#x, y, z er value die possible coordinates banao
# 1, 1, 2 hole [[0,0,0], [0,0, 1]] ei vabe hobe
# ei list er vetor je values gulo ache seigu jog kore jano
#n er theke boro na hoi
     

x = int(input())
y = int(input())
z = int(input())
matrix = [x, y, z]

#generate random numbers between 0 to x
flat = [num for num in range(x)]
# flat = [row for row in matrix for num in row]
# Output: [1, 2, 3, 4, 5, 6]

print(flat)