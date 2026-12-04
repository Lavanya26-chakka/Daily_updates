numbers=[1, 2, 3, 2, 4, 5, 3, 6, 2]
count={}
for i in numbers:
    if i in count:
        count[i]+=1
    else:
        count[i]=1

for i in count:
    if count[i]>1:
        print(i,"repeated",count[i],"times")