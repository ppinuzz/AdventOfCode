#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advent of Code 2026 - Day 3

Created on Thu Dec  3 12:12:25 2026

@author: Andrea Pinardi <andreapinardi319@gmail.com>
"""

from time import perf_counter

#filename = 'D3_test.in'
filename = 'D3.in'

with open(filename, 'r') as file:
	# remove trailing '\n' automatically
    data = file.read().splitlines()


#%% PUZZLE 1

start_time = perf_counter()

squares = 0
# turn list of strings into list of lists, i.e. a char matrix
data = list(map(list, data))
R = len(data)
C = len(data[0])
for i in range(R):
    for j in range(C):
        char = data[i][j]
        if char == '.':
            continue
        # char is '#' => look for other # on the same line
        for k in range(j+1, C):
            if data[i][k] == '#':
                # possible upper side of the square => check the two lower 
                # corners
                L = k - j
                if i+L < R:
                    if data[i+L][j] == '#' and data[i+L][j+L] == '#':
                        squares += 1

print(f'Squares found: {squares}')
elapsed_time_1 =  perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_1:.3f} s')


#%% PUZZLE 2

start_time = perf_counter()

# only look for the rotated squares
rot_squares = 0
for i in range(R):
    for j in range(C):
        char = data[i][j]
        if char == '.':
            continue
        # char is '#' => look for other # on the right and below the current #
        for k in range(i+1, R):
            for n in range(j+1, C):
                if data[k][n] == '.':
                    continue
                # found 2nd corner => calculate the rotation/shift to get the
                # other two corners
                dx = n - j
                dy = k - i
                if i+dx < R and k+dx < R and j-dy >= 0 and n-dy >= 0:
                    if data[i+dx][j-dy] == '#' and data[k+dx][n-dy] == '#':
                        rot_squares += 1
                    
print(f'Rotated squares found: {rot_squares}')
print(f'Total number of squares: {squares+rot_squares}')
elapsed_time_2 = perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_2:.3f} s')

print(f'Total time: {elapsed_time_1+elapsed_time_2:.3f} s')

