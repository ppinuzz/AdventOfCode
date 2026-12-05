#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advent of Code 2026 - Day 5

Created on Sat Dec  5 12:07:08 2026

@author: Andrea Pinardi <andreapinardi319@gmail.com>
"""

from time import perf_counter
from itertools import product

#filename = 'D5_test.in'
filename = 'D5.in'

with open(filename, 'r') as file:
	# remove trailing '\n' automatically
    data = file.read().splitlines()[0]


def read_operation(code, operand):
    # 1st and last are the [ and] 
    code = code[1:-1]
    if code in '0123456789':
        # add to the right 
        operand = operand*10 + int(code) 
    elif '*' in code:
        # remove '*' 
        operand = operand * int(code[1:])
    elif '/' in code:
        # round down = truncate
        operand = int(operand / int(code[1:]))
    elif '->' in code:
        A = str(code[0])
        B = str(code[-1])
        operand = int(str(operand).replace(A, B))
    elif 'oct' in code:
        # remove prexif '0o'
        operand = int(oct(operand)[2:])
    elif 'bksp' in code:
        # remove rightmost digit
        operand = int(operand/10)
    else:
        raise ValueError('Wut is dis shit??')
    return operand


#%% PUZZLE 1

start_time = perf_counter()

buttons = data.split()
nums = set()
codes = []
len_old = len(nums)
for N in range(4):
    for combo in product(buttons, repeat=N):
        if combo == ('[9]', '[*9]', '[1->9]'):
            pass
        out = 0
        for i in range(N):
            out = read_operation(combo[i], out)
        nums.add(out)
        if len(nums) > len_old:
            codes.append((out, combo))
            len_old = len(nums)
            print(codes[-1])

print(f'Sum of all: {sum(nums)}')
elapsed_time_1 =  perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_1:.3f} s')


#%% PUZZLE 2

start_time = perf_counter()
# code...
elapsed_time_2 = perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_2:.3f} s')

print(f'Total time: {elapsed_time_1+elapsed_time_2:.3f} s')

