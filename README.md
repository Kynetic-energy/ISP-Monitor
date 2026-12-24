# ISP Monitor

A lightweight Python application that monitors your internet connection by periodically checking your public IP address and ISP information.

It records changes in your public IP and ISP, stores connection history in a CSV file, and provides a locally hosted web dashboard to view current connection information and historical events.

## Features

- Periodically checks public IP and ISP information using the IPinfo API.
- Detects changes in public IP address, ASN, and network name.
- Records connection events with timestamps.
- Stores connection history locally in a CSV file.
- Provides a locally hosted web dashboard.
- Displays current connection information and historical records.
- Can be configured to start automatically with Windows through a Startup folder shortcut.
- Runs in the background without opening a terminal window.
- Supports manual shutdown through the dashboard.
- Includes light and dark dashboard themes.
- Maintains application and error logs.

## Requirements

- Windows 10 or later.
- Python 3.10 or later.
- An active internet connection.
- Access to the IPinfo API (`https://ipinfo.io/json`).

### Python Modules

The application uses Python's standard library, so no external Python packages are required.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Kynetic-energy/ISP-Monitor.git
   ```

2. Navigate to the project directory:

   ```bash
   cd ISP-Monitor
   ```

3. Run the setup script:

   ```bash
   python setup.py
   ```

The setup script creates the necessary desktop and Windows startup shortcuts, then launches the monitor in the background.

**Note:** PowerShell must be available to create Windows shortcuts.

## Usage

### Opening the Dashboard

After setup, open the **ISP Monitor Dashboard** desktop shortcut.

Alternatively, visit:

http://127.0.0.1:8000

### Monitoring

- The application checks your public IP and ISP information every 5 minutes.
- The dashboard refreshes its displayed information every 30 seconds.
- Historical connection events are displayed in a table.
- Use the Refresh button to manually update the dashboard.

### Stopping the Application

Click the **Stop** button on the dashboard and confirm the action.

This shuts down the monitoring process and disables automatic startup.

### Starting Again

Run `python setup.py` from the project directory, or use the **Start ISP Monitor** desktop shortcut.

This recreates the startup shortcut and launches the application.

## Project Structure

```
ISP-Monitor/
│
├── main.py                 # Application entry point and lifecycle management
├── setup.py                # Windows startup and desktop shortcut setup
├── monitor.py              # Periodic monitoring and change detection
├── ip_fetcher.py           # Fetches public IP and ISP information
├── csv_manager.py          # Handles CSV initialization and data management
├── server.py               # Local HTTP server and API endpoints
├── logger.py               # Application logging configuration
│
├── data/
│   ├── isp_history.csv     # Connection history
│   └── isp_monitor.log     # Application logs
│
├── templates/
│   └── index.html          # Dashboard HTML
│
├── static/
│   ├── style.css           # Dashboard styling
│   └── script.js           # Dashboard functionality
│
├── README.md
└── .gitignore
```

## How It Works

1. **Data Fetching:** The application periodically requests public IP and ISP information from the IPinfo API.

2. **Change Detection:** Each observation is compared with the previous recorded connection information to identify changes in public IP address, ASN, or network name.

3. **Data Storage:** Observations and detected events are timestamped and stored in a local CSV file.

4. **Background Monitoring:** A separate thread handles periodic monitoring while the HTTP server serves the dashboard.

5. **Web Dashboard:** A local HTTP server provides the dashboard and API endpoints for retrieving current connection information and history.

6. **Lifecycle Management:** A threading event coordinates shutdown, allowing the monitoring thread and HTTP server to terminate cleanly.

## Limitations and Notes

- The application currently supports Windows only.
- Internet access is required for retrieving IP and ISP information.
- ISP and network information depends on the data provided by IPinfo and may not always identify the actual service provider accurately.
- The dashboard is hosted locally and is accessible at `127.0.0.1:8000`.
- Connection history is stored locally and is not synchronized to a remote server.
- Stopping the application removes its automatic startup shortcut. Run the setup script again to re-enable it.