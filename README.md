# Port Scanner Tool 

A simple port scanner in Python using the `socket` library.  
It scans ports **1–1024** on a given host/IP and shows which ones are open.

## Features
- Scans common TCP ports
- Identifies open ports
- Uses a 1-second timeout to avoid delays

## Usage
```bash
python3 dev.py
```
Enter the target host or IP when prompted.

## Future Improvements
- Custom port ranges
- Multi-threaded scanning
- Service detection (detect which service is running on a port)
- Export results to a file
