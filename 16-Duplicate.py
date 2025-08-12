# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. Duplicate

a = [8,1,5,1,0,4,5,10,1]

def DuplicateRemovalSimple(a,n):
    a.sort()
    print(a[0],end=" ")
    for i in range(n-1):
        if a[i] != a[i+1]:
            print(a[i+1],end=" ")
    return

#DuplicateRemovalSimple(a,len(a))

def DuplicateRemoval(a,n):
    m = max(a)
    b = [0 for i in range(m+1)]   
        
    for j in range(n):
        b[a[j]] = 1
        
    for k in range(m+1):
        if b[k] == 1:
            print(k, end=" ")
            
    return

DuplicateRemoval(a,len(a))