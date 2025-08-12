# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. LCS

def LCS(v,w):
    import numpy as np
    s = np.zeros((len(v)+1,len(w)+1)) 
    b = np.zeros((len(v),len(w)))
    for i in range(1,len(v)+1):
        for j in range(1,len(w)+1):
            if v[i-1] == w[j-1]:
                s[i,j] = max([s[i-1,j],s[i,j-1],s[i-1,j-1]+1]) 
                
                if s[i,j] == s[i-1,j-1]+1:
                    b[i-1,j-1] = 0         # 0 = digonal
                elif s[i,j] == s[i-1,j]:
                    b[i-1,j-1] = 1         # 1 = vertical
                else:
                    b[i-1,j-1] = 2         # 2 = horizontal
                  
            else:
                s[i,j] = max([s[i-1,j],s[i,j-1],s[i-1,j-1]])
                
                if s[i,j] == s[i-1,j]:
                    b[i-1,j-1] = 1         # 1 = vertical
                elif s[i,j] == s[i,j-1]:
                    b[i-1,j-1] = 2         # 2 = horizontal
                else:
                    b[i-1,j-1] = 0         # 0 = diagonal
                
    return (s,b)

s,b = LCS('atgttat','atcgtac') 

#print(LCS('atgttat','atcgtac'))

def PrintLCS(b,v,i,j):           
    if i == 0 or j == 0:
        return
    if b[i-1,j-1] == 0:
        PrintLCS(b,v,i-1,j-1)
        print(v[i-1],end="")       
    else:
        if b[i-1,j-1] == 1:
            PrintLCS(b,v,i-1,j)
            print(v[i-1],end="")
        else:
            PrintLCS(b,v,i,j-1)
            print("-",end="")
            
def PrintAllLCS(b,w,i,j):             
    if i == 0 or j == 0:
        return
    if b[i-1,j-1] == 0:
        PrintAllLCS(b,w,i-1,j-1)
        print(w[j-1],end="")         
    else:
        if b[i-1,j-1] == 1:
            PrintAllLCS(b,w,i-1,j)
            print("-",end="") 
        else:
            PrintAllLCS(b,w,i,j-1)
            print(w[j-1],end="") 


PrintLCS(b,'atgttat',7,7)
print()
PrintAllLCS(b,'atcgtac',7,7)

