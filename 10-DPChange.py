# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. DPChange

def DPChange(M,c,d):
    bestNumCoins = [j for j in range(M+1)]    
    bestNumCoins[0] = 0
    for m in range(1,M+1):
        bestNumCoins[m] = float("inf")
        for i in range(1,d+1):
            if m >= c[i-1]:
                if bestNumCoins[m-c[i-1]] + 1 < bestNumCoins[m]:
                    bestNumCoins[m] = bestNumCoins[m-c[i-1]] + 1
                    
    return bestNumCoins[M]

print(DPChange(9,[1,3,7],3))