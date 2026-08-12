# Content Planner

A lightweight weekly planner for Windows that helps schedule recurring content releases. Uses a 7‑day layout starting Monday, showing a 2‑week rolling window with one line per day (EU date format). Each day marks Free/Paid content and includes checkboxes for recording and scheduling status.

## Features

- **Weekly View**: 7-day layout starting on Monday
- **2-Week Rolling Window**: Shows current week and next week
- **EU Date Format**: DD.MM.YYYY format for dates (compact DD.MM. in table)
- **Content Types**: Mark days as Free or Paid content
- **Status Tracking**: Checkboxes for recording and scheduling status
- **Auto-Save**: Every change is automatically saved - no manual save needed!
- **Smart Auto-Assignment**: Configure which content type appears on which weekday automatically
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
- **Date**: Displayed in compact EU format (DD.MM.)
- **Day**: Day of the week (Mon-Sun)
- **Content Type**: Select Free or Paid content
- **Recorded**: Checkbox to mark when content is recorded
- **Scheduled**: Checkbox to mark when content is scheduled

#### Controls

- **⚙ Settings**: Open settings to configure auto-assignment of content types by weekday
- **← Previous Week**: Navigate to the previous week
- **Next Week →**: Navigate to the next week
- **Load Plan**: Load a previously saved plan
- **Export CSV**: Export your plan to CSV format
- **Save Indicator**: Shows "✓ Saved" when changes are automatically saved

#### Auto-Save Feature

Every change you make is automatically saved to `content_plan.json` immediately. You'll see a "✓ Saved" indicator appear briefly in the navigation bar after each change. No need to manually save!

#### Smart Auto-Assignment

Configure content types to automatically appear on specific weekdays:

1. Click the **⚙ Settings** button
2. For each weekday, select "Free", "Paid", or leave empty
3. Click **Save Settings**

Now when you navigate to weeks with no existing data, those weekdays will automatically have the configured content type pre-selected. This saves you from manually selecting the same pattern every week!

**Example Setup:**
- Monday, Wednesday, Friday → Free
- Tuesday, Thursday → Paid
- Saturday, Sunday → (empty - no automatic assignment)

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

Your plan is automatically saved to `content_plan.json` in the same directory. Settings are stored in `content_planner_settings.json`.

**Plan JSON Format:**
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

**Settings JSON Format:**
```json
{
  "weekday_content_types": {
    "0": "Free",
    "1": "Paid",
    "2": "Free",
    "3": "Paid",
    "4": "Free"
  }
}
```
(Where 0=Monday, 1=Tuesday, ..., 6=Sunday)

## File Structure

```
/workspace/
├── content_planner.py            # GUI version (requires tkinter)
├── content_planner_cli.py        # CLI version (works everywhere)
├── README.md                     # This file
├── content_plan.json             # Saved plan data (auto-created)
└── content_planner_settings.json # Weekday auto-assignment settings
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
