#!/bin/bash
#
# Setup automated sync for Bay Smokes menu
# Run this script to enable 6-hour automatic updates
#

echo "==============================================="
echo "BAY SMOKES MENU - AUTOMATION SETUP"
echo "==============================================="
echo ""

# Check if cron is installed
if ! command -v crontab &> /dev/null; then
    echo "Installing cron..."
    sudo apt install -y cron
fi

# Start cron service
sudo systemctl enable cron
sudo systemctl start cron

# Add cron job for 6-hour sync
SCRIPT_PATH="/home/openclawuser/.openclaw/workspace/scripts/sync-baysmokes.sh"

# Remove existing entry if present
crontab -l 2>/dev/null | grep -v "sync-baysmokes" | crontab -

# Add new cron job (every 6 hours)
(crontab -l 2>/dev/null; echo "0 */6 * * * $SCRIPT_PATH >> /home/openclawuser/.openclaw/workspace/data/cron.log 2>&1") | crontab -

echo "✅ Cron job added!"
echo ""
echo "Sync schedule: Every 6 hours"
echo "  - 00:00 (midnight)"
echo "  - 06:00 (6 AM)"
echo "  - 12:00 (noon)"
echo "  - 18:00 (6 PM)"
echo ""
echo "To verify: crontab -l"
echo "To remove: crontab -r"
echo ""
