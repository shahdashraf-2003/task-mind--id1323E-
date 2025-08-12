'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
# this task 5 that decodes the matrix and it start with the colums not the rows #

n = int(input("enter the number of rows:"))
m = int(input("enter the number of columns:"))
x = 0
y = 0
matrix = []
for i in range(n):  
    row = []
    x = input("enter MATRIX in row wise")
    row.append(x)
    matrix.append(row)

for i in range(m): 
    for j in range(n):  
        while(matrix[i][j].isalpha()) :   #this to check if the character is alphabitic or not   or we can check the size of each character if it has the same size of alphabitics
            y = str(y) + matrix[i][j]
        else:
            continue


   
print(y+(matrix-y))


        

    
     
     

     




