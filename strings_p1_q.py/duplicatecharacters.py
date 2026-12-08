#string methods

g1="India has Different Cultures."
print(g1)
print(len(g1))
print(type(g1))
print(g1[1:3])
print(g1[::-1])
print(g1[::2])
print(len([1,2,3,4]))
print(g1.upper())
print(g1.lower())
print(g1.capitalize())
print(g1.casefold())
x=g1.center(5,"!")
print(x)
y=g1.count('u')
print(y)
print(g1.count('a'))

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



#Find the second most repeated character
name="aabbccddd"
set5={}
for i in name:
    if i in set5:
        set5[i]=set5[i]+1
    else:
        set5[i]=1
print(set5)            

max_count=max(set5.values())
second_count=0

for i in set5.values():
    if i<max_count and i>second_count:
        second_count=i
for key in set5:
    set5[key]==second_count
    result=key
print(result, "is second most repeated",second_count)

#Find the smallest word in a sentence
sentence="Python is very easy"
words=sentence.split()
smallest=""
for i in words:
    if len(i)<len(smallest):
        smallest=i

print(smallest) 

#Find the common characters between two strings
s1="hello"
s2="world"
s3=""
for i in s1:
    if i in s2 and i not in s3:
        s3=s3+i
print(s3)  

#Compress a string using character counts
name="aaabbbcccdddd"
s4={}
result=""
for i in name:
    if i in s4:
        s4[i]=s4[i]+1
    else:
        s4[i]=1    
print(s4)
for i in s4:
    result=result+str(s4[i])+i
print(result)       
