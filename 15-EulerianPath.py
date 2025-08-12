# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. Eulerian path

import numpy as np

vertices = ["AT","CG","GT","TA","TG"]
Graph_matrix = np.array([[0,0,0,0,1],[0,1,1,0,0],[0,0,0,1,1],[1,0,0,0,0],[0,1,0,0,0]])
n = len(vertices) 
num_edges = 7

def dfs(start_value,cnt,ans):      
    if cnt == num_edges:
        print(ans)
        return
    for i in range(n):
        if Graph_matrix[start_value,i] == 1:
            Graph_matrix[start_value,i] = 0
            dfs(i,cnt+1,ans+str(vertices[i][1]))
            Graph_matrix[start_value,i] = 1     

def main():    
    degree = [0 for l in range(n)]
    for i in range(n):
        for j in range(n):
            degree[i] += Graph_matrix[i,j] - Graph_matrix[j,i]
    for k in range(n):
        if degree[k] == 1:
            start = k    
    dfs(start,0,vertices[start])
    
main()