# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. SimpleReversalSort

def SimpleReversalSort(pi):
    for i in range(1,len(pi)):
        j = pi.index(i)        
        if j != i-1:
            temp = pi[i-1]
            pi[i-1] = pi[j]
            pi[j] = temp 
            print(pi)
        if pi == list(range(1,len(pi)+1)):
            return
        
SimpleReversalSort([6,1,2,3,4,5])