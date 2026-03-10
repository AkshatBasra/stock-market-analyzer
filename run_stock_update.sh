#!/bin/bash

# go to project directory
cd /home/proton/stock-market-analyzer || exit

# activate virtual environment
source .venv/bin/activate

# create timestamp
echo "===== $(date '+%Y-%m-%d %H:%M:%S') =====" >> stock_update.log

# run updater and append stdout + stderr
python update_sql.py >> stock_update.log 2>&1

# add newline separator
echo "" >> stock_update.log