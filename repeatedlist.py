numbers=[12,3,4,12,6,6,5,3]

count={}
for i in numbers:
    if i in count:
        count[i]+=1
    else:
        count[i]=1
print(count)            