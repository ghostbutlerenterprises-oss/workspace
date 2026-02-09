#!/bin/bash
# Daily Bay Smokes Menu Update
# Runs every day at 6:00 AM

cd /home/openclawuser/.openclaw/workspace/scripts

# Log file
LOG_FILE="/home/openclawuser/.openclaw/workspace/logs/menu_update.log"
mkdir -p /home/openclawuser/.openclaw/workspace/logs

echo "========================================" >> $LOG_FILE
echo "$(date): Starting menu update" >> $LOG_FILE

# Run updater
python3 baysmokes_menu_updater.py >> $LOG_FILE 2>&1

# Check result
if [ $? -eq 0 ]; then
    echo "$(date): ✅ Update successful" >> $LOG_FILE
else
    echo "$(date): ❌ Update failed" >> $LOG_FILE
    # Could send alert here
fi

echo "" >> $LOG_FILE
