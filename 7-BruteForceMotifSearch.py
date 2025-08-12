# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Pakorn Sagulkoo 6380064520
# 2. BruteForceMotifSearch

def Score(s,DNA,l):
  seq = []
  score = [0,0,0,0]
  all_max_score = []
  for i in range(len(s)):
    seq.append(DNA[i][s[i]:s[i]+l])
  for j in range(len(seq[0])):
    for k in range(len(seq)):
      if seq[k][j] == 'a':
        score[0] = score[0] + 1
      elif seq[k][j] == 't':
        score[1] = score[1] + 1
      elif seq[k][j] == 'c':
        score[2] = score[2] + 1
      else:
        score[3] = score[3] + 1
    max_score = max(score)
    all_max_score.append(max_score)
    score = [0,0,0,0]
  return sum(all_max_score)

def BruteForceMotifSearch(DNA,t,n,l):
  import itertools
  bestScore = 0
  all_s = []
  for i in range(t):
    all_s.append(list(range(n-l+1)))
  for s in itertools.product(*all_s):   
    if Score(s,DNA,l) > bestScore:
      bestScore = Score(s,DNA,l)
      bestMotif = s
  return bestMotif

print(BruteForceMotifSearch(['atcgtt','ctggga','acgtgg'],3,6,4))