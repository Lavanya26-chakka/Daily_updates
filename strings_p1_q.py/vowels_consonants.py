def vowels_consonants(text):
    vowels=set("aeiou")
    v=0
    c=0
    for i in text.lower():
        if i in vowels:
            v=v+1
        else:
            c=c+1
    return v,c

out=vowels_consonants("Hello python ")
print(out)                