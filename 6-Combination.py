# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. Combination

def NextLeaf(a,L,k):
  for i in range(L-1,-1,-1):
    if a[i] < k:
      a[i] = a[i] + 1
      return a
    else:
      a[i] = 0
  return a

def permutations(lst,m):
  perm_lst = []
  lst_index = list(range(m))
  check_lst = list(lst_index)
  
  while True:
    n = len(lst_index)
    for j in range(len(lst_index)-1):
      if lst_index[j] in lst_index[j+1:]:
        n = n - 1
    if n == len(lst_index):
      lst_value = []
      for k in lst_index:
        lst_value.append(lst[k])
      perm_lst.append(lst_value)    
    lst_index = NextLeaf(lst_index,m,len(lst)-1)
    if lst_index == check_lst:
      break
  for l in perm_lst:
    print(l) 
    
def combinations(lst,m):
  perm_lst = []
  lst_index = list(range(m))  
  check_lst = list(lst_index)
  
  while True:
    n = len(lst_index)
    for j in range(len(lst_index)-1):
      if lst_index[j] in lst_index[j+1:]:
        n = n - 1
    if n == len(lst_index):
      lst_value = []      
      for k in lst_index:
        lst_value.append(lst[k])
    lst_value.sort()
    if lst_value not in perm_lst:
      perm_lst.append(lst_value)    
    lst_index = NextLeaf(lst_index,m,len(lst)-1)    
    if lst_index == check_lst:
      break
  for l in perm_lst:
    print(l)
    
combinations([1,2,3,4],2)