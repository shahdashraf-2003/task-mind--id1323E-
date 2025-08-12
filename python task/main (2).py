'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
# this task 3 that makes apassword  from random numbers and characters#

import random
import string


num=int(input("enter the length of password you want"))
   
   
def function_pass()  :

  
   x=string .ascii_lowercase  #for small letters
   y=string .ascii_uppercase  #for capital letter
   z=string.digits           
   l=string .punctuation      #for special characters
   total=x+y+z+l
   result=random.sample(total,num)
   return ''.join(result)
password=function_pass()
print(password)


        

    
     
     

     




