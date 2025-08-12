# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. MergeSort

def Merge(a,b):
    n1 = len(a)
    n2 = len(b)
    c = [0 for l in range(n1+n2)]       
    a.append(float('inf'))
    b.append(float('inf'))
    i = 0
    j = 0
    for k in range(n1+n2):
        if a[i] < b[j]:
            c[k] = a[i]
            i = i + 1
        else:
            c[k] = b[j]
            j = j + 1
    return c
            
def MergeSort(c):
    n = len(c)
    if n == 1:
        return c
    divide = int(n//2)
    left = c[:divide]
    right = c[divide:]
    sortedLeft = MergeSort(left)
    sortedRight = MergeSort(right)
    sortedList = Merge(sortedLeft,sortedRight)
    return sortedList

print(MergeSort([20,4,7,6,1,3,9,5]))