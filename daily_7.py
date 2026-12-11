#file operations
file1=open('sample.txt','r')
f1=file1.read()
print(f1)
file1.close()




f=open('sample.txt','r')
content1=f.read()
print(len(content1))


f=open('sample.txt','r')
content3=f.readlines()
print(len(content3))

with open('sample.txt','r') as f3:
    updated_content=f3.read().split()
updated_content1=[i for i in updated_content if i!='now']
print(''.join(updated_content1))

#os module

import os
print(os.listdir())
print(os.getcwd())
os.chdir("c://Users")
print(os.getcwd())