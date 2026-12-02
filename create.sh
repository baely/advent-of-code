#!/bin/bash

# Get current year and day
YEAR=$(date +%Y)
DAY=$(date +%d)

# Use command line argument if provided, otherwise use YEAR/DAY
TARGET_DIR=${1:-"$YEAR/$DAY"}

# Validate target directory format
if [[ ! "$TARGET_DIR" =~ ^[0-9]{4}/[0-9]{2}$ ]]; then
    echo "Error: TARGET_DIR must be in format YYYY/DD"
    exit 1
fi

FILE_1="$TARGET_DIR/1.py"
FILE_2="$TARGET_DIR/2.py"

if [ -f "$FILE_1" ]; then
    # Subsequent run - copy part 1 to part 2 if part 2 is missing or empty
    if [ ! -s "$FILE_2" ]; then
        cp "$FILE_1" "$FILE_2"
    fi
    # Open part 2 in PyCharm
    pycharm "$FILE_2"
else
    # First run - create directory and copy templates
    mkdir -p "$TARGET_DIR"
    cp ./template/1.py "$FILE_1"
    [ -f "$TARGET_DIR/input.txt" ] || cp ./template/input.txt "$TARGET_DIR/"

    # Open files in PyCharm
    pycharm "$TARGET_DIR/input.txt" "$FILE_1"
fi
