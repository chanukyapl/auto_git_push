#!/bin/bash
if [ $# -ne 2 ]; then
    echo "Usage: $0 /path/to/executable /path/to/repo"
    exit 1
fi
EXEC_PATH=$1
REPO_PATH=$2
PLIST_FILE="$HOME/Library/LaunchAgents/com.auto_git_push.plist"
cat > "$PLIST_FILE" <<EOL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple Computer//DTD PLIST 1.0//EN"
   "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.auto_git_push</string>
    <key>ProgramArguments</key>
    <array>
        <string>$EXEC_PATH</string>
    </array>
    <key>WorkingDirectory</key>
    <string>$REPO_PATH</string>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
</dict>
</plist>
EOL
launchctl load "$PLIST_FILE"
echo "macOS service created and loaded."