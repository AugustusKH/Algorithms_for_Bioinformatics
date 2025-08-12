# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 3. Selection

def HANOITOWERS(n,fromPeg,toPeg):
    if n == 1:
        print("Move disk from peg", fromPeg, "to peg", toPeg)
        return 
    unusedPeg = 6 - fromPeg - toPeg
    HANOITOWERS(n-1,fromPeg,unusedPeg)
    print("Move disk from peg", fromPeg, "to peg", toPeg)
    HANOITOWERS(n-1,unusedPeg,toPeg)
    return
    
HANOITOWERS(4,1,3)