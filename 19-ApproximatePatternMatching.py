# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. Approximate pattern matching

def ApproximatePatternMatching(p,t,k):
    n = len(p)
    m = len(t)
    p = " " + p
    t = " " + t    
    
    for i in range(1,m-n+2):
        dist = 0
        for j in range(1,n+1):
            if t[i+j-1] != p[j]:
                dist = dist + 1
        if dist <= k:
            print("Found at",i,"in t")
            print(t[1:])
            new_p = p[1:]
            for o in range(i-1):
                new_p = " " + new_p
            print(new_p)
            print()

ApproximatePatternMatching('CGTTCAGGGGA','TATTCGTACATAGGATTTCA',3)