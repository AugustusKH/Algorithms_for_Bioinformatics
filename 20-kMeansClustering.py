# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. kMeansClustering

def kMeanClustering(V,k):
    import random
    from scipy.spatial import distance
    
    X = random.sample(V,k)                   
    
    while True:
        new_X = [[] for p in range(k)]
        lst_cluster = [[] for i in range(k)]
        
        for j in V:
            dist_min = float("inf")
            for l in range(len(X)):
                dst = distance.euclidean(j,X[l])
                if dst < dist_min:
                    dist_min = dst
                    index_closest = l
            lst_cluster[index_closest].append(j)
            
        for m in range(len(lst_cluster)):
            for n in range(len(V[0])):
                total = 0
                for o in range(len(lst_cluster[m])):
                    total = total + lst_cluster[m][o][n]
                avr = total/len(lst_cluster[m])
                new_X[m].append(round(avr,2)) 
                
        if X == new_X:
            return X, lst_cluster
        else:
            X = new_X   

V = [(10,10),(10,9),(4,3),(9.5,8.5),(4.5,2.5),(10.5,12),(5,11),(2.7,2),(9.7,9),(10.2,9.2)] 

centre,cluster = kMeanClustering(V,3) 
centre_tuple = []

for i in centre:
    centre_tuple.append(tuple(i))
    
print("Centre set is", centre_tuple)
print()
print("Cluster set is", cluster)  