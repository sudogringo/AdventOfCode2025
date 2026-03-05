#!/bin/bash

# Script to create folder and grab input data
if [ -z "$1" ]; then
    echo "Usage: $0 daynumber"
    exit 1
fi

full_number=$(printf "%02d" "$1")

# Create a new tmux session and run the command
mkdir $"day"$full_number
curl -b $(<session.txt) https://adventofcode.com/2025/day/$1/input >> $"day"$full_number/input.txt
