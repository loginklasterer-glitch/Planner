# Content Planner

A lightweight weekly planner for Windows that helps schedule recurring content releases. Uses a 7‑day layout starting Monday, showing a 2‑week rolling window with one line per day (EU date format). Each day marks Free/Paid content and includes checkboxes for recording and scheduling status.

## Features

- **Weekly View**: 7-day layout starting on Monday
- **2-Week Rolling Window**: Shows current week and next week
- **EU Date Format**: DD.MM.YYYY format for dates
- **Content Types**: Mark days as Free or Paid content
- **Status Tracking**: Checkboxes for recording and scheduling status
- **Data Persistence**: Saves your plan to a JSON file
- **Windows Compatible**: Built for Windows environment

## Requirements

- Python 3.7+
- tkinter (usually included with Python on Windows) - for GUI version
- No additional dependencies for CLI version

## Installation

1. Ensure Python 3.7+ is installed on your machine
2. Clone or download this repository
3. Run the application:

**GUI Version (Windows with tkinter):**
```bash
python content_planner.py
```

**CLI Version (Any platform):**
```bash
python content_planner_cli.py
```

## Usage

### GUI Version (Windows with tkinter)

#### Main Interface

The planner displays a 2-week view (14 days) with the following columns:
- **Date**: Displayed in EU format (DD.MM.YYYY)
- **Day**: Day of the week (Monday-Sunday)
- **Content Type**: Select Free or Paid content
- **Recorded**: Checkbox to mark when content is recorded
- **Scheduled**: Checkbox to mark when content is scheduled

#### Controls

- **← Previous Week**: Navigate to the previous week
- **Next Week →**: Navigate to the next week
- **Save Plan**: Save your current plan to a JSON file
- **Load Plan**: Load a previously saved plan
- **Export CSV**: Export your plan to CSV format

### CLI Version (Any platform)

#### Commands

When running the CLI version, you'll see an interactive menu:

1. **Edit a day**: Enter a date (DD.MM.YYYY or YYYY-MM-DD) to edit content type, recorded, and scheduled status
2. **Previous week**: View previous week (simplified in CLI)
3. **Next week**: View next week (simplified in CLI)
4. **Save plan**: Save to content_plan.json
5. **Export CSV**: Export current view to CSV file
6. **Reload plan**: Reload from content_plan.json
7. **Exit**: Close the application

### Data Storage

Your plan is automatically saved to `content_plan.json` in the same directory. You can also manually save/load different plan files.

**JSON Format:**
```json
{
  "2025-01-06": {
    "content_type": "Free",
    "recorded": true,
    "scheduled": false
  },
  "2025-01-07": {
    "content_type": "Paid",
    "recorded": false,
    "scheduled": true
  }
}
```

## File Structure

```
/workspace/
├── content_planner.py       # GUI version (requires tkinter)
├── content_planner_cli.py   # CLI version (works everywhere)
├── README.md                # This file
└── content_plan.json        # Saved plan data (created on first save)
```

## Troubleshooting

### tkinter not available (GUI version)

If you get an error about tkinter not being available:
- **Windows**: tkinter is usually included with Python. Reinstall Python and ensure "tcl/tk" is selected.
- **Linux**: Install with `sudo apt-get install python3-tk` (Debian/Ubuntu) or equivalent for your distro.
- **Mac**: tkinter should be included with official Python builds from python.org.

As an alternative, use the CLI version which works without tkinter:
```bash
python content_planner_cli.py
```

## License

MIT License
