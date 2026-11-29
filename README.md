# IP Information Collector – Windows Security Research

## Overview

This project is a Python-based security research experiment that demonstrates how Windows applications can collect basic system information and communicate with an external Discord webhook.

It consists of two Python scripts that demonstrate different Windows and networking concepts.

## Features

### System Information Collection

- Retrieves the local IP address.
- Retrieves the computer hostname.
- Handles basic exceptions.

### Network Communication

- Uses Python's `requests` library.
- Demonstrates HTTP POST requests.
- Sends collected information to a Discord webhook.

### Windows Registry

- Demonstrates interaction with the Windows Registry.
- Creates an entry in the current user's Windows Run registry key.
- Demonstrates application persistence mechanisms.

### File Operations

- Demonstrates copying executable files.
- Uses Python's `os` and `shutil` modules.

## Technologies Used

- Python
- Requests
- Socket
- Windows Registry (`winreg`)
- OS
- Shutil

## Educational Purpose

This project explores several cybersecurity concepts:

- Windows persistence mechanisms
- Basic system information gathering
- HTTP communication
- Discord webhook integration
- Windows Registry interaction

Understanding these techniques is useful for learning how security software identifies potentially unwanted or malicious behavior.

## Security Notice

This project is intended strictly for educational purposes and controlled security research.

The combination of automatic execution, file copying and external data transmission can resemble malware behavior.

Do not deploy or use this software on systems without explicit authorization.

**The project should only be studied in an isolated, controlled environment.**
