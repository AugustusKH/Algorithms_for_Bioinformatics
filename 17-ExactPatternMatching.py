# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. Exact pattern matching

def PatternMatching(p,t):
    n = len(p)
    m = len(t)
    for i in range(m-n+1):
        if t[i:i+n] == p:
            print(i+1)
            
PatternMatching("GCAT","CGCATC")