def common_elements(list1, list2):
    s2=set(list2)
    s1=set()
    result= []
    for i in list1:
        if i in s2 and i not in s1:
            result.append(i)
            s1.add(i)
    return result

print(common_elements([5, 1, 2, 4, 2], [2, 4, 5, 9]))



#or
list1=[5, 1, 2, 4, 2]
list2=[2, 4, 5, 9]

result=set(list1)&(set(list2))

print(result)