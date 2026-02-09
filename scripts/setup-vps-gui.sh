#!/bin/bash
#
# OpenClaw VPS GUI Setup Script
# Automates installation of Xfce desktop, Chrome, and VNC server
# For 24/7 browser automation with Google authentication
#

set -e  # Exit on error

echo "=========================================="
echo "  OpenClaw VPS GUI Setup Script"
echo "  Version 1.0"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print status
print_status() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Check if running as root
if [ "$EUID" -eq 0 ]; then 
   print_error "Please do not run as root. Run as your user with sudo access."
   exit 1
fi

# Get VPS IP
VPS_IP=$(hostname -I | awk '{print $1}')

echo "Step 1/8: Updating system packages..."
echo "=========================================="
sudo apt update && sudo apt upgrade -y
print_status "System updated"

echo ""
echo "Step 2/8: Installing Xfce desktop environment..."
echo "=========================================="
sudo apt install -y xfce4 xfce4-goodies xfce4-terminal
print_status "Xfce desktop installed"

echo ""
echo "Step 3/8: Installing VNC server..."
echo "=========================================="
sudo apt install -y tightvncserver
print_status "VNC server installed"

echo ""
echo "Step 4/8: Installing Google Chrome..."
echo "=========================================="
if ! command -v google-chrome &> /dev/null; then
    wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
    sudo apt install -y ./google-chrome-stable_current_amd64.deb || true
    sudo apt --fix-broken install -y
    rm -f google-chrome-stable_current_amd64.deb
    print_status "Google Chrome installed"
else
    print_status "Google Chrome already installed"
fi

echo ""
echo "Step 5/8: Setting up VNC configuration..."
echo "=========================================="

# Create .vnc directory
mkdir -p ~/.vnc

# Set VNC password
print_warning "You will now set a VNC password. This is separate from your system password."
print_warning "Remember this password - you'll need it to connect via VNC!"
echo ""
vncserver :1 || true
sleep 2
vncserver -kill :1 || true

# Create xstartup script for Xfce
cat > ~/.vnc/xstartup << 'EOF'
#!/bin/bash
unset SESSION_MANAGER
unset DBUS_SESSION_BUS_ADDRESS

# Start Xfce
exec startxfce4 &
EOF

chmod +x ~/.vnc/xstartup
print_status "VNC configuration created"

echo ""
echo "Step 6/8: Configuring Chrome for automation..."
echo "=========================================="

# Create Chrome launch script with required flags
cat > ~/launch-chrome.sh << 'EOF'
#!/bin/bash
# Launch Chrome with required flags for automation

/usr/bin/google-chrome-stable \
    --no-sandbox \
    --disable-dev-shm-usage \
    --disable-gpu \
    --disable-background-timer-throttling \
    --disable-renderer-backgrounding \
    --disable-backgrounding-occluded-windows \
    --remote-debugging-port=9222 \
    --user-data-dir=~/.chrome-automation \
    "$@"
EOF

chmod +x ~/launch-chrome.sh
print_status "Chrome automation script created"

echo ""
echo "Step 7/8: Creating startup scripts..."
echo "=========================================="

# Create VNC start script
cat > ~/start-vnc.sh << 'EOF'
#!/bin/bash
echo "Starting VNC server on display :1 (port 5901)..."
vncserver :1 -geometry 1920x1080 -depth 24
echo "VNC server started!"
echo "Connect to: YOUR_VPS_IP:5901"
EOF

chmod +x ~/start-vnc.sh

# Create VNC stop script
cat > ~/stop-vnc.sh << 'EOF'
#!/bin/bash
echo "Stopping VNC server..."
vncserver -kill :1
echo "VNC server stopped."
EOF

chmod +x ~/stop-vnc.sh

print_status "Startup scripts created"

echo ""
echo "Step 8/8: Starting VNC server..."
echo "=========================================="
vncserver :1 -geometry 1920x1080 -depth 24
print_status "VNC server started"

echo ""
echo "=========================================="
echo "  SETUP COMPLETE!"
echo "=========================================="
echo ""
echo -e "${GREEN}VNC Server is running on port 5901${NC}"
echo ""
echo "Connection Details:"
echo "  - VNC Address: ${VPS_IP}:5901"
echo "  - VNC Password: (what you just set)"
echo ""
echo "Next Steps:"
echo "  1. Install a VNC client on your home computer:"
echo "     - Windows: RealVNC Viewer or TightVNC"
echo "     - Mac: Screens or RealVNC Viewer"
echo "     - Linux: Remmina or Vinagre"
echo ""
echo "  2. Connect to: ${VPS_IP}:5901"
echo "     Enter your VNC password when prompted"
echo ""
echo "  3. In the VNC session, open Chrome and:"
echo "     - Sign into ghostbutlerenterprises@gmail.com"
echo "     - Open the Bay Smokes Google Sheet"
echo "     - Install the OpenClaw Browser Relay extension"
echo "     - Click the extension icon to attach to Roy"
echo ""
echo "Management Scripts:"
echo "  - Start VNC: ~/start-vnc.sh"
echo "  - Stop VNC:  ~/stop-vnc.sh"
echo "  - Launch Chrome for automation: ~/launch-chrome.sh"
echo ""
echo -e "${YELLOW}Note: If VNC stops when you disconnect, run: ~/start-vnc.sh${NC}"
echo ""
echo "=========================================="
