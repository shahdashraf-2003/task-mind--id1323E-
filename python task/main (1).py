'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
# this task 2 that takes max number from each list to get the max result of the squaring operation#
k = int(input("Enter number of lists: "))
m = int(input("Enter number used with modulo operator: "))
lists = {}
x = 0  

for i in range(k):
    number = list(map(float, input("Enter numbers separated by spaces: ").split()))  
    lists[f"list{i+1}"] = number 
    maximum_number = max(number) 
    x = x + (maximum_number * maximum_number)  # Calculate sum of squares
    
result = x % m
print(result)
        

    
     
     

     




