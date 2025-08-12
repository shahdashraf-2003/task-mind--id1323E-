'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
# this task 1 that takes input from user like name and summing numbers and whatever info he want to add using dictionary#
name= input("enter your name :")
sum1= int(input("enter first number for summing:"))
sum2=int(input("enter second for summing :"))
summing=sum1+sum2

diff1=int(input("enter first number for difference:"))

diff2=int(input("enter second number for difference:"))

diff=diff1-diff2
x=input("enter whatever information you want:")
dict={ "name1":name, "sum":summing , "diff1":diff ,  "info":x}
print(dict.values())



