# Keystroke Logger

A simple Python-based background application that monitors typing activity and saves it to a local text file.

## Features

- Monitors keyboard activities in the background.
- Filters and cleans up common keystrokes (e.g., Space, Enter, Shift, Ctrl, Alt).
- Saves logged activity to a local `activity_log.txt` file in the same directory.

## Prerequisites

- Python 3.x
- `pynput` library

## Installation

1. Ensure Python 3.x is installed on your system.
2. Install the necessary dependency using pip:
   ```bash
   pip install pynput
   ```

## Usage

1. Run the script from the command line:
   ```bash
   python editor.py
   ```
2. The script will run continuously, logging all typing activity. To stop it, you may need to interrupt the process using `Ctrl+C` in your terminal or kill the Python process.
3. Open `activity_log.txt` in the same directory to view the recorded data.

## Disclaimer

**Educational & Personal Use Only**: This tool is designed strictly for educational purposes and personal productivity tracking. Do not use this tool on any system where you do not have explicit permission from the owner. The author assumes no responsibility or liability for any misuse or legal consequences caused by this program.
