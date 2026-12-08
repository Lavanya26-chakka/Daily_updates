#write a program that read a text file count each word occurs and then prints word occurrence more than once


file=open("sample.txt",'r')
f1=file.read()
print(f1)
words=f1.split()
s3={}
for i in words:
    if i in s3:
        s3[i]=s3[i]+1
    else:
        s3[i]=1
print(s3)  

for key in s3:
    if s3[key]>1:
        print(key,":   this word is repeated more than one time", s3[key])

#file.close()