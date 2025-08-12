# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. BruteForceChange

def BruteForceChange(M,c,d): 
    import itertools
    smallestNumberOfCoins = float("inf")
    max_array = [(M//i) + 1 for i in c]
    all_array = []    
    bestChange = []
    
    for j in max_array:
        all_array.append(range(j))
        
    for k in itertools.product(*all_array):
        n = 0
        valueOfCoins = 0
        
        for l in k:
            value_each = l * c[n]
            valueOfCoins = valueOfCoins + value_each
            n = n + 1
        
        if valueOfCoins == M:
            numberOfCoins = sum(k)
            if numberOfCoins < smallestNumberOfCoins:
                smallestNumberOfCoins = numberOfCoins
                bestChange = k
                
    return bestChange
            
M = int(input("Enter amount of money: "))
c = list(map(int,input("Enter value of coin: ").strip().split()))
d = int(input("Enter number of coin type: "))

print("Here is your change.")
bestChange = BruteForceChange(M,c,d)

for i in range(d):
    print(str(bestChange[i]) + ".0 coin(s) of " + str(c[i]))
 
    
    