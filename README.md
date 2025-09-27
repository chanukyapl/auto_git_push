# Auto Git Push Package

This package lets you build and run an auto git push system for Linux, macOS, and Windows.

## Usage

### Build
./build.sh

### Linux Service
./setup_service_linux.sh /path/to/executable /path/to/repo

### macOS Service
./setup_service_mac.sh /path/to/executable /path/to/repo

### Windows Task Scheduler
setup_service_win.bat "C:\path\to\executable.exe" "C:\path\to\repo"

## Requirements
- Python 3
- Git installed