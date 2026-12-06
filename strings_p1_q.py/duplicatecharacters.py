#. Find duplicate characters in a string.

name="lavanya"
set1={}
for i in name:
    if i in set1:
        set1[i]=set1[i]+1
        #print(set1[i])
    else:
        set1[i]=1 
print(set1)                  

for key in set1:
    if set1[key]>1:
        print(key," is duplicate character and repeated this many times",set1[key])



#Count the frequency of each character.

name="chakka manikanta narayana kumar"
set2={}
for i in name:
    if i in set2:
        set2[i]=set2[i]+1
    else:
        set2[i]=1
print(set2)     



#Find unique characters in a string.

name="soma sundari"
set3=[]
for i in name:
    if name.count(i)==1:
        set3.append(i)
        
print(set3)


#Remove duplicate characters from a string.
name="lavanya"
set4={}
for i in name:
    if i in set4:
        set4[i]=set4[i]+1
    else:
        set4[i]=1

print(set4)
result=""
for key in set4:
    if set4[key]==1:
        result=result+key
print(result)


#anagrams of a string
s1="listen"
s2="silent"
if sorted(s1)==sorted(s2):
    print("anagram")
else:
    print("not anagram")    


#return first non-repeated string.

def non_repeated(text):
    text1={}
    for i in text:
        if i in text1:
            text1[i]=text1[i]+1
        else:
            text1[i]=1
    for i in text:
        if text1[i]==1:
            print(i)
            break 
out=non_repeated("hello world")         


#reverse each word in sentence

quote="knowledge is divine"
words=quote.split()
result=[]
for i in words:
    result.append(i[::-1])
print(" ".join(result))    

#Count the number of words in a sentence.

quote="knowledge is divine"
words=quote.split()
count=0
for i in words:
    count=count+1
print(count)


#Find the longest word in a sentence.

quote="knowledge is divine"
words=quote.split()
result=[]
longest=""
for i in words:
    if len(i)>len(longest):
        longest=i

print(longest)        
