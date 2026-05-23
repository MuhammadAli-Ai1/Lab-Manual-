#list1=[1,2,3,4,5,6,7,"ali", 85.99]
#      0 1 2 3 4 5 6   7     8                indexing(address ya location, starting from 0)
#print(list1)
#print(list1[7])                      #print index number 7 from list1
#print(list1[7],list1[3])             #print index 7 and 3 from list1
#print(list1[0], end=" is ")          #multiple print statement in a singlr line 
#print(list1[7])
#print(len(list1))                    #length of list1
#print(type(list1))                   #type of list1
#print(list1[0:7])                    #list slicing
#print(list1[1::5])
#print(list1[-3:-1])

list2=[3,4,2,8,5,1,6,9,7]
list2.sort()
print(list2)
list2.sort(reverse=True)
print(list2)                                   
list2.insert(0,"ali")
print(list2)
list2[5]=100
print(list2)
last_list= list2.pop(0)
print(list2)
