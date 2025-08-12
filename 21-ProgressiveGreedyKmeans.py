# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. ProgressiveGreedyK-means

def SquaredErrorDistortion(V,X):
    from scipy.spatial import distance    
    sum_square = 0     
    for i in V:
        dist_min = float("inf")
        for j in X:
            dist = distance.euclidean(i,j)
            if dist < dist_min:
                dist_min = dist
        sum_square = sum_square + (dist_min**2)
    SED = round(sum_square/len(V),2)    
    return SED

def AbitraryPartition(V,k):  
    import random
    lst_cluster = []
    n = len(V)//k    
    for i in range(k):
        lst_cluster.append(random.sample(V,n))
        for j in lst_cluster:
            for l in j:
                if l in V:
                    V.remove(l)                    
    if len(V) != 0:
        lst_cluster[0].extend(V)        
    return lst_cluster 

def CenterPointArray(cluster,k):
    X = [[] for i in range(k)]   
    for j in range(k):
        for l in range(len(cluster[0][0])):
            total = 0
            for m in range(len(cluster[j])):
                total = total + cluster[j][m][l]            
            avr = total/len(cluster[j])            
            X[j].append(round(avr,2))
    return X

def MoveElement(element_interest,cluster_target,lst_cluster):
    new_lst_cluster = []
    for i in lst_cluster:
        if element_interest in i:
            if len(i) > 1:
                x = list(i)
                x.remove(element_interest)
                new_lst_cluster.append(x)
            else:
                new_lst_cluster = list(lst_cluster)
                break
        elif lst_cluster.index(i) == cluster_target:
            y = list(i)
            y.append(element_interest)
            new_lst_cluster.append(y)
        else:
            new_lst_cluster.append(i)
                    
    return new_lst_cluster    
    
def ProgressiveGreedyKMeans(V,k):    
    lst_random = list(V)    
    lst_cluster = AbitraryPartition(lst_random,k) 
    X = CenterPointArray(lst_cluster,k)
        
    while True:                     
        bestChange = 0               
        
        for i in range(k):
            remain_element = list(set(V)-set(lst_cluster[i]))
            
            for j in remain_element:                
                temp_cluster = MoveElement(j,i,lst_cluster)                 
                re_X = CenterPointArray(temp_cluster,k)
                cost_P = SquaredErrorDistortion(V,X)
                cost_P_move = SquaredErrorDistortion(V,re_X)
                
                if cost_P_move < cost_P:
                    if abs(cost_P_move - cost_P) > bestChange:
                        bestChange = abs(cost_P_move - cost_P)
                        element_interest = j
                        cluster_interest = i
                            
        if bestChange > 0:
            lst_cluster = MoveElement(element_interest,cluster_interest,lst_cluster)
            X = CenterPointArray(lst_cluster,k)
        else:
            return lst_cluster
            
        
V = [(10,10),(10,9),(4,3),(9.5,8.5),(4.5,2.5),(10.5,12),(5,11),(2.7,2),(9.7,9),(10.2,9.2)]

P = ProgressiveGreedyKMeans(V,3)
print("Cluster set is", P)