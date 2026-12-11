#create a module for sub,add,mul,div module and build a menu trigger calculator 
#and it should ask like mul,add,sub and div.

import menu_drive
a=int(input("enter any number that should be integer:"))
b=int(input("enter any number that should be integer"))
input_for_calculation=int(input("enter which operation should we have to perform:"))

if input_for_calculation==1:
    print(menu_drive.add(a,b))

elif input_for_calculation==2:
    print(menu_drive.sub(a,b))

elif input_for_calculation==3:
    print(menu_drive.sub(a,b)) 

elif input_for_calculation==4:
    print(menu_drive.mul(a,b)) 

else:
    print("choice is invalid")         
