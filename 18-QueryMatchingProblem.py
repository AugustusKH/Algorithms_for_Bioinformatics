# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. Query matching problem

def QueryMatching(q,t,n,k):
    l = len(q)
    m = len(t)
    q = " " + q
    t = " " + t    
    
    for h in range(1,l-n+2):
        p = q[h:h+n]
        p = " " + p       
        for i in range(1,m-n+2):
            dist = 0            
            for j in range(1,n+1):
                if t[i+j-1] != p[j]:
                    dist = dist + 1 

            if dist <= k:
                print("Found at",h,"in q and at",i,"in t")
                print(t[1:])     
                new_p = p[1:]
                for o in range(i-1):
                    new_p = " " + new_p
                print(new_p)
                print()

QueryMatching('CGTTCAGGGGA','TATTCGTACATAGGATTTCA',6,2)