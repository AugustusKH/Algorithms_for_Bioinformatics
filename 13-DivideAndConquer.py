# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. Divide and Conquer Searching

def BaseSearch(Seq,lst_index,base):
    n = len(Seq)  
    divide = int(n//2)      
    if n == 1:                     
        return Seq
    else:
        if Seq[divide-1] == base:
            global position                        
            position = lst_index[divide]                                               
        else:                            
            left = Seq[:divide]
            left_index = lst_index[:divide]
            right = Seq[divide:]
            right_index = lst_index[divide:]
            leftSearch = BaseSearch(left,left_index,base)
            rightSearch = BaseSearch(right,right_index,base)       
    return position
                
def main(Seq,base):
    lst_index = list(range(len(Seq)))    
    try:        
        position = BaseSearch(Seq,lst_index,base) 
        print("Found", base, "at position", position)
    except:
        print("Not found", base)
        
#main('ATCGTNGATGATCCCTTTAACGTA','N')
#main('ATCGTTGATGANCCCTTTAACGTA','N')
#main('TTCGTGTACTGTATG','N')