'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
# this task 4 that edits the image using pillow #

from PIL import Image,ImageChops
box=(0,0,500,500)   
before=Image.open("/content/beach-sunset-evening-y6-1024x768.jpg")
after=before.crop(box)
total=ImageChops.difference(before, after)



after.save("new.png")
total.save("total.png")



   
   


        

    
     
     

     




