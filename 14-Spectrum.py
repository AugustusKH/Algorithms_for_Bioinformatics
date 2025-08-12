# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. Spectrum

def spectrum(seq,l):
    n = len(seq)
    lst = []    
    for i in range(n-l+1):
        lst.append(seq[i:i+l])        
    lst.sort()        
    return lst

#print(spectrum('ACGGCGTGCA',3))

def compare_spectrum(seq1,seq2):
    l = 1
    while True:
        spec_seq1 = spectrum(seq1,l)
        spec_seq2 = spectrum(seq2,l)
        
        if spec_seq1 == spec_seq2:
            print()
            print(spec_seq1)
            print(spec_seq2)
            print("Same spectrum of ",l,"-mers",sep="")            
        else:
            print()
            print(spec_seq1)
            print(spec_seq2)
            print("Different spectrum of ",l,"-mers",sep="")
            break
        
        if l == len(seq1) or l == len(seq2):
            break
        
        l = l + 1
        
compare_spectrum('ATGGCGTGCA','ATGCGTGGCA')