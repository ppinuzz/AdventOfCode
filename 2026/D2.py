#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advent of Code 2026 - Day 2

Created on Wed Dec  2 08:39:09 2026

@author: Andrea Pinardi <andreapinardi319@gmail.com>
"""

from time import perf_counter

#filename = 'D2_test.in'
filename = 'D2.in'

with open(filename, 'r') as file:
	# remove trailing '\n' automatically
    data = file.read().splitlines()
    # input is a single string => split into chars
    data = list(data[0])

start_time = perf_counter()


#%% PUZZLE 1

def robot_travel(codes, data):
    # for convenience: longest list of next moves as long as the input 
    # (ignore 1st red, as it's the starting point)
    codes_rep = list(codes * len(data))[1:]
    tot = 0
    for move in data:
        # find index of the 1st occurrence (where the robot will jump)
        try:
            pos = codes_rep.index(move)
        except ValueError as e:
            # if the move is not in the list, move to next
            continue
        # if 1 step is taken, index is 0 => add 1 to count the step
        tot += pos + 1
        # remove the travelled portion of the string
        codes_rep = codes_rep[pos+1:]
    return tot


codes = 'roygbv'
tot = robot_travel(codes, data)
print(f'Total travelled distance: {tot}')

elapsed_time_1 =  perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_1:.3f} s')


#%% PUZZLE 2

def maximise_path_length(codes, data):
    new_data = []
    # initial point: always 'r'
    move = 'r'
    while len(data) > 0:
        # look for the furthest point: either the same colour or the one to the
        # left of it
        if move in data:
            new_data.append(move)
            pos = data.index(move)
            data.pop(pos)
        else:
            delta = 1
            while delta < len(codes):
                try:
                    idx_new_move = codes.index(move)-delta
                    new_move = codes[idx_new_move]
                    pos = data.index(new_move)
                    new_data.append(new_move)
                    data.pop(pos)
                    # if it worked, move to next instruction
                    break
                except ValueError as e:
                    # no more codes of that type available, move to the next
                    # code => increase delta to go further away
                    delta += 1
                    continue
        move = new_data[-1]
    return new_data


start_time = perf_counter()
new_path = maximise_path_length(codes, data)
new_tot = robot_travel(codes, new_path)
print(f'Total travelled distance: {new_tot}')

elapsed_time_2 = perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_2:.3f} s')

print(f'Total time: {elapsed_time_1+elapsed_time_2:.3f} s')