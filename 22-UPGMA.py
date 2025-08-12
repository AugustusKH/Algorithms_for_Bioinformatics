# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 1. UPGMA

import numpy as np
import pandas as pd

d = {
    "A": pd.Series([float("NaN"), 19, 27, 8, 33, 18, 13], index=["A", "B", "C", "D", "E", "F", "G"]),
    "B": pd.Series([31, 18, 36, 1, 13], index=["C", "D", "E", "F", "G"]),
    "C": pd.Series([26, 41, 32, 29], index=["D", "E", "F", "G"]),
    "D": pd.Series([31, 17, 14], index=["E", "F", "G"]),
    "E": pd.Series([35, 28], index=["F", "G"]),
    "F": pd.Series([12], index=["G"]),
    "G": pd.Series([float("NaN") for i in range(7)], index=["A", "B", "C", "D", "E", "F", "G"]), 
}

df = pd.DataFrame(d)

def getIndexes(dfObj, value):
    ''' Get index positions of value in dataframe i.e. dfObj.'''
    listOfPos = list()
    # Get bool dataframe with True at positions where the given value exists
    result = dfObj.isin([value])
    # Get list of columns that contains the value
    seriesObj = result.any()
    columnNames = list(seriesObj[seriesObj == True].index)
    # Iterate over list of columns and fetch the rows indexes where value exists
    for col in columnNames:
        columnTrue = result[col]
        rows = list(columnTrue[columnTrue == True].index)
        for row in rows:
            listOfPos.append((row, col))
    # Return a list of tuples indicating the positions of value in the dataframe
    return listOfPos[0][0], listOfPos[0][1]

def average_pair_dist(D,lst_Ci,lst_Cj):
    sum_dist = 0
    D_logic_na = D.isna()
    for i in lst_Ci:
        for j in lst_Cj:
            if D_logic_na.loc[i,j] != True:
                sum_dist = sum_dist + D.loc[i,j]
            else:
                sum_dist = sum_dist + D.loc[j,i]
    avr_dist = round(sum_dist/(len(lst_Ci)*len(lst_Cj)),2)
    return avr_dist   
    
def MergeData(D,df,Ci,Cj):    
    C_merge = Ci + Cj
    C_merge_lst = list(C_merge)
    C_merge_lst.sort()
    C_merge_str = ""
    
    for i in C_merge_lst:
        C_merge_str = C_merge_str + i
    
    df_mod = df.drop(labels=[Ci,Cj],axis=0)
    df_mod = df_mod.drop(labels=[Ci,Cj],axis=1)
    
    list_row = list(df_mod.index.values)           
    lst_dist_col = []    
    
    for j in list_row:
        dist1 = average_pair_dist(D,C_merge_lst,list(j))
        lst_dist_col.append(dist1)    
    
    df_mod[C_merge_str] = lst_dist_col    
    
    lst_column = list(df_mod.columns)    
    lst_dist_row = []
    
    for k in lst_column:
        dist2 = average_pair_dist(D,C_merge_lst,list(k))
        lst_dist_row.append(dist2)
    
    df_mod.loc[C_merge_str] = lst_dist_row
    
    df_mod = df_mod.sort_index(axis = 0)
    df_mod = df_mod.sort_index(axis = 1)    
     
    for l in list(df_mod.columns):
        df_mod.loc[l,l:] = float("NaN")
    
    return df_mod
    
def UPGMA(D,n):
    temp_df = D.copy()
    print(temp_df)
    
    while True:
        if temp_df.size == 1:
            break
        
        minValuesObj1 = temp_df.min()
        minValuesObj2 = minValuesObj1.min()
        Ci,Cj = getIndexes(temp_df, minValuesObj2)
        temp_df = MergeData(D,temp_df,Ci,Cj)
        print()
        print(temp_df)
        
UPGMA(df,len(df))    