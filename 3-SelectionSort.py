# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 3. Selection sort

def IndexOfMin(array,first,last):
    index = first - 1
    for k in range(first, last):
        if array[k] < array[index]:
            index = k            
    return index

def SelectionSort(a,n):
    for i in range(1,n):
        j = IndexOfMin(a,i,n)
        tmp = a[i-1]
        a[i-1] = a[j]
        a[j] = tmp    
    return a

def RecursiveSelectionSort(a,first,last):
    if first < last:
        index = IndexOfMin(a,first,last)
        tmp = a[first - 1]
        a[first - 1] = a[index]
        a[index] = tmp
        a = RecursiveSelectionSort(a, first + 1, last)
    return a
        
print(SelectionSort([19,15,9,11,3,7],6))
print(RecursiveSelectionSort([19,15,9,11,3,7],1,6))