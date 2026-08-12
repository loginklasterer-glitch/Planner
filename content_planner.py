#!/usr/bin/env python3
"""
Content Planner - A lightweight weekly planner for scheduling recurring content releases.
Uses a 7-day layout starting Monday, showing a 2-week rolling window with EU date format.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import json
from datetime import datetime, timedelta
import csv


class ContentPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Content Planner")
        self.root.geometry("900x600")
        
        # Start from the current week's Monday
        self.current_monday = self.get_current_monday()
        
        # Data structure to hold plan information
        # Key: date string (YYYY-MM-DD), Value: dict with content_type, recorded, scheduled
        self.plan_data = {}
        
        self.create_widgets()
        self.load_plan()
        
    def get_current_monday(self):
        """Get the Monday of the current week."""
        today = datetime.now().date()
        # Monday is weekday 0
        days_since_monday = today.weekday()
        return today - timedelta(days=days_since_monday)
    
    def create_widgets(self):
        """Create all UI widgets."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Content Planner", font=('Helvetica', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=(0, 10))
        
        # Navigation frame
        nav_frame = ttk.Frame(main_frame)
        nav_frame.grid(row=1, column=0, sticky=tk.W, pady=(0, 10))
        
        self.prev_week_btn = ttk.Button(nav_frame, text="← Previous Week", command=self.prev_week)
        self.prev_week_btn.grid(row=0, column=0, padx=5)
        
        self.next_week_btn = ttk.Button(nav_frame, text="Next Week →", command=self.next_week)
        self.next_week_btn.grid(row=0, column=1, padx=5)
        
        self.week_label = ttk.Label(nav_frame, text="", font=('Helvetica', 11))
        self.week_label.grid(row=0, column=2, padx=20)
        
        # Create the table frame
        table_frame = ttk.Frame(main_frame)
        table_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        table_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Headers
        headers = ["Date", "Day", "Content Type", "Recorded", "Scheduled"]
        widths = [100, 100, 150, 100, 100]
        
        for i, (header, width) in enumerate(zip(headers, widths)):
            label = ttk.Label(table_frame, text=header, font=('Helvetica', 10, 'bold'), 
                            borderwidth=1, relief="solid", padding=5)
            label.grid(row=0, column=i, sticky=(tk.W, tk.E))
            table_frame.columnconfigure(i, minsize=width)
        
        # Store row widgets for 14 days (2 weeks)
        self.row_widgets = []
        
        # Create 14 rows (2 weeks)
        for row in range(1, 15):
            row_data = {}
            
            # Date label
            date_label = ttk.Label(table_frame, text="", padding=5, anchor='w')
            date_label.grid(row=row, column=0, sticky=(tk.W, tk.E))
            row_data['date'] = date_label
            
            # Day label
            day_label = ttk.Label(table_frame, text="", padding=5, anchor='w')
            day_label.grid(row=row, column=1, sticky=(tk.W, tk.E))
            row_data['day'] = day_label
            
            # Content type combobox
            content_var = tk.StringVar(value="")
            content_combo = ttk.Combobox(table_frame, textvariable=content_var, 
                                        values=["Free", "Paid"], state="readonly", width=15)
            content_combo.grid(row=row, column=2, padx=2, pady=2, sticky=(tk.W, tk.E))
            row_data['content_type'] = content_var
            
            # Recorded checkbox
            recorded_var = tk.BooleanVar(value=False)
            recorded_check = ttk.Checkbutton(table_frame, variable=recorded_var)
            recorded_check.grid(row=row, column=3, padx=2, pady=2)
            row_data['recorded'] = recorded_var
            
            # Scheduled checkbox
            scheduled_var = tk.BooleanVar(value=False)
            scheduled_check = ttk.Checkbutton(table_frame, variable=scheduled_var)
            scheduled_check.grid(row=row, column=4, padx=2, pady=2)
            row_data['scheduled'] = scheduled_var
            
            self.row_widgets.append(row_data)
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, sticky=tk.E, pady=(15, 0))
        
        save_btn = ttk.Button(button_frame, text="Save Plan", command=self.save_plan)
        save_btn.grid(row=0, column=0, padx=5)
        
        load_btn = ttk.Button(button_frame, text="Load Plan", command=self.load_plan_dialog)
        load_btn.grid(row=0, column=1, padx=5)
        
        export_btn = ttk.Button(button_frame, text="Export CSV", command=self.export_csv)
        export_btn.grid(row=0, column=2, padx=5)
        
        # Update the display
        self.update_display()
    
    def update_display(self):
        """Update the date and day labels for all 14 days."""
        for i, row_data in enumerate(self.row_widgets):
            current_date = self.current_monday + timedelta(days=i)
            
            # Format date in EU format (DD.MM.YYYY)
            date_str = current_date.strftime("%d.%m.%Y")
            row_data['date'].config(text=date_str)
            
            # Day name
            day_name = current_date.strftime("%A")
            row_data['day'].config(text=day_name)
            
            # Store the date key for data retrieval
            row_data['date_key'] = current_date.strftime("%Y-%m-%d")
            
            # Load existing data if available
            if row_data['date_key'] in self.plan_data:
                data = self.plan_data[row_data['date_key']]
                row_data['content_type'].set(data.get('content_type', ''))
                row_data['recorded'].set(data.get('recorded', False))
                row_data['scheduled'].set(data.get('scheduled', False))
            else:
                row_data['content_type'].set("")
                row_data['recorded'].set(False)
                row_data['scheduled'].set(False)
        
        # Update week label
        end_date = self.current_monday + timedelta(days=13)
        self.week_label.config(
            text=f"{self.current_monday.strftime('%d.%m.%Y')} - {end_date.strftime('%d.%m.%Y')}"
        )
    
    def prev_week(self):
        """Navigate to previous week."""
        self.current_monday -= timedelta(days=7)
        self.update_display()
    
    def next_week(self):
        """Navigate to next week."""
        self.current_monday += timedelta(days=7)
        self.update_display()
    
    def collect_plan_data(self):
        """Collect current plan data from all rows."""
        plan_data = {}
        for row_data in self.row_widgets:
            if hasattr(row_data, 'date_key'):
                plan_data[row_data['date_key']] = {
                    'content_type': row_data['content_type'].get(),
                    'recorded': row_data['recorded'].get(),
                    'scheduled': row_data['scheduled'].get()
                }
        return plan_data
    
    def save_plan(self, filepath=None):
        """Save the current plan to a JSON file."""
        if filepath is None:
            filepath = 'content_plan.json'
        
        try:
            # Collect all data from current view
            current_data = self.collect_plan_data()
            
            # Merge with existing data
            self.plan_data.update(current_data)
            
            with open(filepath, 'w') as f:
                json.dump(self.plan_data, f, indent=2)
            
            messagebox.showinfo("Success", f"Plan saved to {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save plan: {str(e)}")
    
    def load_plan_dialog(self):
        """Open file dialog to load a plan."""
        filepath = filedialog.askopenfilename(
            title="Load Plan",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filepath:
            self.load_plan(filepath)
    
    def load_plan(self, filepath='content_plan.json'):
        """Load plan from a JSON file."""
        try:
            with open(filepath, 'r') as f:
                self.plan_data = json.load(f)
            self.update_display()
        except FileNotFoundError:
            # File doesn't exist yet, that's okay
            pass
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load plan: {str(e)}")
    
    def export_csv(self):
        """Export the current plan to CSV format."""
        filepath = filedialog.asksaveasfilename(
            title="Export to CSV",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filepath:
            try:
                with open(filepath, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(['Date', 'Day', 'Content Type', 'Recorded', 'Scheduled'])
                    
                    for row_data in self.row_widgets:
                        date_key = row_data.get('date_key', '')
                        content_type = row_data['content_type'].get()
                        recorded = 'Yes' if row_data['recorded'].get() else 'No'
                        scheduled = 'Yes' if row_data['scheduled'].get() else 'No'
                        
                        writer.writerow([
                            row_data['date'].cget('text'),
                            row_data['day'].cget('text'),
                            content_type,
                            recorded,
                            scheduled
                        ])
                
                messagebox.showinfo("Success", f"Plan exported to {filepath}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export CSV: {str(e)}")


def main():
    root = tk.Tk()
    app = ContentPlanner(root)
    root.mainloop()


if __name__ == "__main__":
    main()
