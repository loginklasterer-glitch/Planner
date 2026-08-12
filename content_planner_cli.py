#!/usr/bin/env python3
"""
Content Planner - A lightweight weekly planner for scheduling recurring content releases.
Uses a 7-day layout starting Monday, showing a 2-week rolling window with EU date format.

This is a command-line version that works without GUI dependencies.
"""

import json
from datetime import datetime, timedelta
import csv
import os


class ContentPlanner:
    def __init__(self, data_file='content_plan.json'):
        self.data_file = data_file
        self.plan_data = {}
        self.load_plan()
    
    def get_current_monday(self):
        """Get the Monday of the current week."""
        today = datetime.now().date()
        days_since_monday = today.weekday()
        return today - timedelta(days=days_since_monday)
    
    def load_plan(self):
        """Load plan from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.plan_data = json.load(f)
                print(f"Loaded plan from {self.data_file}")
            except Exception as e:
                print(f"Error loading plan: {e}")
                self.plan_data = {}
        else:
            print("No existing plan found. Starting fresh.")
    
    def save_plan(self):
        """Save plan to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.plan_data, f, indent=2)
            print(f"Plan saved to {self.data_file}")
        except Exception as e:
            print(f"Error saving plan: {e}")
    
    def display_week(self, start_monday):
        """Display a 2-week view starting from the given Monday."""
        print("\n" + "=" * 80)
        end_date = start_monday + timedelta(days=13)
        print(f"Week View: {start_monday.strftime('%d.%m.%Y')} - {end_date.strftime('%d.%m.%Y')}")
        print("=" * 80)
        
        headers = ["Date", "Day", "Content Type", "Recorded", "Scheduled"]
        print(f"{headers[0]:<15} {headers[1]:<12} {headers[2]:<15} {headers[3]:<12} {headers[4]:<12}")
        print("-" * 80)
        
        for i in range(14):  # 14 days (2 weeks)
            current_date = start_monday + timedelta(days=i)
            date_str = current_date.strftime("%d.%m.%Y")
            day_name = current_date.strftime("%A")
            date_key = current_date.strftime("%Y-%m-%d")
            
            # Get data for this date
            data = self.plan_data.get(date_key, {})
            content_type = data.get('content_type', '')
            recorded = '✓' if data.get('recorded', False) else ''
            scheduled = '✓' if data.get('scheduled', False) else ''
            
            print(f"{date_str:<15} {day_name:<12} {content_type:<15} {recorded:<12} {scheduled:<12}")
        
        print("-" * 80)
    
    def edit_day(self, date_key):
        """Edit a specific day's data."""
        print(f"\nEditing {date_key}")
        
        if date_key not in self.plan_data:
            self.plan_data[date_key] = {}
        
        data = self.plan_data[date_key]
        
        # Content type
        print(f"Current content type: {data.get('content_type', '(none)')}")
        print("Options: 1=Free, 2=Paid, 0=None")
        choice = input("Select content type: ").strip()
        if choice == '1':
            data['content_type'] = 'Free'
        elif choice == '2':
            data['content_type'] = 'Paid'
        elif choice == '0':
            data['content_type'] = ''
        
        # Recorded
        current = 'Yes' if data.get('recorded', False) else 'No'
        choice = input(f"Recorded? (current: {current}, y/n): ").strip().lower()
        if choice == 'y':
            data['recorded'] = True
        elif choice == 'n':
            data['recorded'] = False
        
        # Scheduled
        current = 'Yes' if data.get('scheduled', False) else 'No'
        choice = input(f"Scheduled? (current: {current}, y/n): ").strip().lower()
        if choice == 'y':
            data['scheduled'] = True
        elif choice == 'n':
            data['scheduled'] = False
    
    def export_csv(self, filepath='content_plan_export.csv'):
        """Export current view to CSV."""
        start_monday = self.get_current_monday()
        
        try:
            with open(filepath, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Date', 'Day', 'Content Type', 'Recorded', 'Scheduled'])
                
                for i in range(14):
                    current_date = start_monday + timedelta(days=i)
                    date_str = current_date.strftime("%d.%m.%Y")
                    day_name = current_date.strftime("%A")
                    date_key = current_date.strftime("%Y-%m-%d")
                    
                    data = self.plan_data.get(date_key, {})
                    content_type = data.get('content_type', '')
                    recorded = 'Yes' if data.get('recorded', False) else 'No'
                    scheduled = 'Yes' if data.get('scheduled', False) else 'No'
                    
                    writer.writerow([date_str, day_name, content_type, recorded, scheduled])
            
            print(f"Exported to {filepath}")
        except Exception as e:
            print(f"Error exporting CSV: {e}")
    
    def run(self):
        """Main interactive loop."""
        while True:
            monday = self.get_current_monday()
            self.display_week(monday)
            
            print("\nOptions:")
            print("1. Edit a day")
            print("2. Previous week")
            print("3. Next week")
            print("4. Save plan")
            print("5. Export CSV")
            print("6. Reload plan")
            print("7. Exit")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                date_input = input("Enter date (DD.MM.YYYY or YYYY-MM-DD): ").strip()
                try:
                    if '.' in date_input:
                        date_obj = datetime.strptime(date_input, "%d.%m.%Y").date()
                    else:
                        date_obj = datetime.strptime(date_input, "%Y-%m-%d").date()
                    date_key = date_obj.strftime("%Y-%m-%d")
                    self.edit_day(date_key)
                except ValueError:
                    print("Invalid date format. Use DD.MM.YYYY or YYYY-MM-DD")
            
            elif choice == '2':
                # For CLI, we'd need to track offset - simplified here
                print("Navigation in CLI version shows current week. Use edit to modify dates.")
            
            elif choice == '3':
                print("Navigation in CLI version shows current week. Use edit to modify dates.")
            
            elif choice == '4':
                self.save_plan()
            
            elif choice == '5':
                self.export_csv()
            
            elif choice == '6':
                self.load_plan()
            
            elif choice == '7':
                print("Goodbye!")
                break
            
            else:
                print("Invalid option. Please try again.")


def main():
    print("=" * 80)
    print("Content Planner - Command Line Version")
    print("=" * 80)
    print("Note: For the best experience on Windows, use the GUI version (requires tkinter)")
    print("This CLI version works on any platform with Python 3.7+")
    print("=" * 80)
    
    planner = ContentPlanner()
    planner.run()


if __name__ == "__main__":
    main()
