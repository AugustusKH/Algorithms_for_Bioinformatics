# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. BruteForcePDP

def Delta(lst):
    Multiset = []
    array = list(lst)
    for i in range(len(array)-1):
        for j in range(i+1,len(array)):
            array[j] = array[j] - array[i]
            Multiset.append(array[j])
    Multiset.sort()
    return Multiset

def BruteForcePDP(L,n):
    import itertools
    M = max(L)   
    
    for i in itertools.combinations(range(1,M), n-2):
        X = [0,M]            
        X.extend(list(i))        
        X.sort()                           
        DX = Delta(X)       
        if DX == L:
            return X       
    print("No Solution")
    
print(BruteForcePDP([2, 2, 3, 3, 4, 5, 6, 7, 8, 10],5))