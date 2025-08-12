# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. Assignment

def assignment(array):
    import itertools
    lst_position = list(itertools.permutations(range(len(array[0])),len(array)))
    all_cost = []
    
    for i in lst_position:
        n = 0
        total = 0
        for j in i:
            total = total + array[n][j]
            n = n + 1
        all_cost.append(total)

    min_position = all_cost.index(min(all_cost))

    for k in range(len(m)):
        print("The",k + 1, "person does the", lst_position[min_position][k] + 1, "job")

m = [[9,2,7,8],[6,4,3,7],[5,8,1,8],[7,6,9,4]]
assignment(m)
        
    

