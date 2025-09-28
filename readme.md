# Nmap Scanner Wrapper

## Description
This simple Python script acts as a wrapper for the Nmap tool. It automates the scanning process, parses the complex output, and presents it in a clean, human-readable report.

## Features
- Accepts a target IP as a command-line argument.
- Runs an `nmap -sV` scan to detect open ports, services, and their versions.
- Parses the Nmap output to extract only the information about open ports.
- Saves the scan results to a dynamic filename (`scan_report_[TARGET_IP].txt`).
- Includes error handling for incorrect usage or if Nmap is not installed.

## How to Use
1.  Make sure you have Nmap installed on your system.
2.  Run the script from your terminal:
    ```bash
    python3 nmap_scanner.py <TARGET_IP>
    ```
    Example:
    ```bash
    python3 nmap_scanner.py 127.0.0.1
    ```
