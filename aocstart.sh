#!/usr/bin/bash

# parent directory of this script (can return '.' as path, not the absolute)
# https://stackoverflow.com/a/1482133/17220538
SCIPT_DIR=$(dirname $0)
# to obtain the cookie: F12 on the AoC page (once logged in) > Storage > Cookies > select https://adventofcode.com/ > cookie "session" in the table > copy it and paste it to the text file
COOKIE_FILE="${SCIPT_DIR}/aoc.cookie"

# read cookie from file
cookie=$(cat "$COOKIE_FILE")

# check whether the user has provided a -y or --year argument
year=""
day=""
# repeat until the number of positional arguments passed to the shell ($#) is > 0
while [[ $# -gt 0 ]]; do
    case "$1" in
        -y|--year)
            year="$2"
			# once you have the value, remove the flag -y and the year number (i.e. shifts the argument list of 2 positions)
            shift 2
            ;;
		-d|--day)
			day="$2"
			shift 2
			;;
		-h|--help)
			# to ensure proper formatting and alignment, use a heredoc with <<EOF (see below)
            cat<<EOF
Usage: aocstart.sh [options]

Create directory and input files for the problem of the day

Options:
	-y, --year	specify year folder (default: current year)
	-d, --day 	specify the day (default: current date)
	-h, --help	print this string
EOF
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done


# if user didn't specify -y (and thus 'year' has length 0), use current year
if [[ -z "$year" ]]; then
    year=$(date +%Y)
fi
if [[ -z "$day" ]]; then
	# get today's day number
	# 1) date +%d	outputs day of the mont with 2 digits (e.g. 03)
	# 2) pass to sed to remove leading 0, if present
	# 3) s/.../.../ = "substitute what's in 1st /.../ with what's in 2nd /.../"
	#	^	start of the line
	#	0*	any number of 0s
	#	since the 2nd /.../ is empty, this replaces all the leading 0s with nothing
	day=$(date +%d | sed 's/^0*//')
fi
# full date string like 'Mon Dec  1 09:20:22 2025'
today=$(date +"%a %b %e %H:%M:%S %Y")

# crate year directory, if it doesn't exist already
mkdir -p "${year}"
python_file="${year}/D${day}.py"
input_file="${year}/D${day}.in"
test_file="${year}/D${day}_test.in"

if [[ -e "${python_file}" ]]; then
	echo "File ${python_file} already exists! Skipping creation..."
	exit 1
else
	# <<EOF 	everything from EOF to the line containing EOF will be treated as 
	# as input to cat (i.e. it will be printed to file here)
	cat > "${python_file}" <<EOF
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advent of Code ${year} - Day ${day}

Created on ${today}

@author: Andrea Pinardi <andreapinardi319@gmail.com>
"""

from time import perf_counter

filename = 'D${day}_test.in'
#filename = 'D${day}.in'

with open(filename, 'r') as file:
	# remove trailing '\n' automatically
    data = file.read().splitlines()


#%% PUZZLE 1

start_time = perf_counter()
# code...

elapsed_time_1 =  perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_1:.3f} s')


#%% PUZZLE 2

start_time = perf_counter()
# code...
elapsed_time_2 = perf_counter() - start_time
print(f'Elapsed time: {elapsed_time_2:.3f} s')

print(f'Total time: {elapsed_time_1+elapsed_time_2:.3f} s')

EOF
	echo "Created ${python_file}, ${input_file} and ${test_file}"
	# trick to create new empty file
	touch "${test_file}"
	echo "Downloading file input from https://adventofcode.com/${year}/day/${day}/input"
	# -f/--fail: make curl return non-zero exit status for HTTP errors
	# silence the verbose output (-s/--silent), but show errors (-S/--show-error)
	# -L/--location: follow HTTP redirects (e.g. "page moved permanently to...")
	# automatically
	# -b/--cookie: specify cookie file with syntax "session=cookieFile"
	# (more general version is -H/--header "HeaderName: value")
	# -o/--output: write output to file rather than stdout
	curl --fail --silent --location --show-error --cookie "session=$cookie" https://adventofcode.com/${year}/day/${day}/input --output "${input_file}"
fi