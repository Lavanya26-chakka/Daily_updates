#Count how many times a character appears

def count_characters(text):
    seen={}
    for i in text:
        if i in seen:
            seen[i]=seen[i]+1
        else:
            seen[i]=1
    return seen

print(count_characters("hello madam"))                


###or


def count_characters(text):
    seen = []

    for i in range(len(text)):
        count = 0

        if text[i] not in seen:
            for j in range(len(text)):
                if text[i] == text[j]:
                    count += 1

            print(text[i], "repeated", count, "times")
            seen.append(text[i])


count_characters("hello madam")


#or
text="hello madam"
seen=[]
for i in text:
    if i not in seen:
        count=text.count(i)
        print(i,"repeated times",count)
        seen.append(i)