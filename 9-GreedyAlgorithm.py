# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. Greedy algorithm

def activities(start,finish):    
    max_set = []
    order = []
    lst_index = finish.index(min(finish))  
    cnt = lst_index + 1
    order.append(cnt)    
    max_set.append([start[lst_index],finish[lst_index]])    
    
    for i in range(lst_index + 1,len(finish)):
        cnt = cnt + 1
        if start[i] >= finish[lst_index]:         
            max_set.append([start[i],finish[i]])
            order.append(cnt)
            lst_index = i
            
    print("The maximum set of activities that can be executed by a single person is")
    
    for j in order:
        print(j, end=" ")
        
    print(tuple(max_set))

activities([0,1,3,5,5,8],[6,2,4,7,9,9])
