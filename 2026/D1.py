#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advent of Code 2026 - Day 1

Created on Tue Dec  1 08:46:47 2026

@author: Andrea Pinardi <andreapinardi319@gmail.com>
"""

from timeit import default_timer as timer
import math

#filename = 'D1_test.in'
filename = 'D1.in'

with open(filename, 'r') as file:
	# remove trailing '\n' automatically
    data = file.read().splitlines()

start_time = timer()


#%% PUZZLE 1

N = 3

IDs = {}
for ID in data:
    if ID in IDs:
        IDs[ID] += 1
    else:
        IDs[ID] = 0

# sort IDs by their count 
# https://stackoverflow.com/a/613218
sorted_IDs = {int(k): v for k, v in sorted(IDs.items(), key=lambda item: item[1])}

commom_IDs = list(sorted_IDs.keys())[-1:-N-1:-1] 
print(f'{N} most common IDs: {commom_IDs}')
prod_IDs = math.prod(commom_IDs)
print(f'Their product: {prod_IDs}') 


#%% PUZZLE 2

rare_IDs = list(sorted_IDs.keys())[0:N] 
print(f'{N} least common IDs: {rare_IDs}')
prod_IDs = math.prod(rare_IDs)
print(f'Their product: {prod_IDs}') 

end_time = timer()
elapsed_time = end_time - start_time
print(f'Elapsed time: {elapsed_time:.3f} s')
