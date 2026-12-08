#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advent of Code 2026 - Day 8

Created on Tue Dec  8 09:18:13 2026

@author: Andrea Pinardi <andreapinardi319@gmail.com>
"""

from time import perf_counter
import yaml

#filename = 'D8_test.in'
filename = 'D8.in'

with open(filename, 'r') as file:
    data = yaml.safe_load(file)

def create_password(data, shift=0):
    seed = data['Seed']
    n = 0
    while len(seed) < data['Password start'] + data['Password length'] + shift:
        string = seed[n:n+n+1]
        seed = seed + string[::-1]
        n += 1
    passwd = seed[data['Password start']-1:data['Password start']-1+data['Password length']]
    return passwd


#%% PUZZLE 1

start_time = perf_counter()
passwd = create_password(data)
print(f'Password: {passwd}')
elapsed_time_1 =  perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_1:.3f} s')


#%% PUZZLE 2

start_time = perf_counter()

print(f'Password: {passwd}')
elapsed_time_2 = perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_2:.3f} s')

print(f'Total time: {elapsed_time_1+elapsed_time_2:.3f} s')

