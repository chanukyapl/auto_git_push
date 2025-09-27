#!/bin/bash
if [ $# -ne 2 ]; then
    echo "Usage: $0 /path/to/executable /path/to/repo"
    exit 1
fi
EXEC_PATH=$1
REPO_PATH=$2
SERVICE_FILE="/etc/systemd/system/auto_git_push.service"
sudo bash -c "cat > $SERVICE_FILE" <<EOL
[Unit]
Description=Auto Git Push Service
After=network.target
[Service]
ExecStart=$EXEC_PATH
WorkingDirectory=$REPO_PATH
Restart=always
User=$USER
[Install]
WantedBy=multi-user.target
EOL
sudo systemctl enable auto_git_push.service
sudo systemctl start auto_git_push.service
echo "Service installed and started."