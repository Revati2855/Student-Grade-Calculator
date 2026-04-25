"""
Student Grade Calculator - Advanced Grade Management Application
Features: Enter marks, Calculate average, Grade letters, Pass/Fail, High/Low, Save to file
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
from datetime import datetime


class StudentGradeCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Grade Calculator")
        self.root.geometry("800x650")
        
        # Colors
        self.bg_color = "#1E1E2E"
        self.sidebar_color = "#2D2D44"
        self.text_color = "#FFFFFF"
        self.accent_color = "#6C5CE7"
        self.success_color = "#00CEC9"
        self.warning_color = "#F39C12"
        self.danger_color = "#E74C3C"
        
        # Data storage
        self.subjects = []
        self.results = []
        
        self.create_ui()
    
    def create_ui(self):
        """Create the main UI"""
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill="both", expand=True)
        
        # Title
        title = tk.Label(
            main_frame,
            text="📊 Student Grade Calculator",
            font=("Arial", 20, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        title.pack(pady=15)
        
        # Input section
        self.create_input_section(main_frame)
        
        # Results section
        self.create_results_section(main_frame)
        
        # Action buttons
        self.create_action_buttons(main_frame)
    
    def create_input_section(self, parent):
        """Create the input section"""
        input_frame = tk.Frame(parent, bg=self.bg_color)
        input_frame.pack(fill="x", padx=20, pady=10)
        
        # Subject name input
        subject_frame = tk.Frame(input_frame, bg=self.bg_color)
        subject_frame.pack(fill="x", pady=5)
        
        tk.Label(
            subject_frame,
            text="Subject Name:",
            font=("Arial", 12),
            bg=self.bg_color,
            fg=self.text_color,
            width=15,
            anchor="w"
        ).pack(side="left")
        
        self.subject_entry = tk.Entry(
            subject_frame,
            font=("Arial", 12),
            bg=self.sidebar_color,
            fg=self.text_color,
            relief="flat"
        )
        self.subject_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Marks input
        marks_frame = tk.Frame(input_frame, bg=self.bg_color)
        marks_frame.pack(fill="x", pady=5)
        
        tk.Label(
            marks_frame,
            text="Marks (0-100):",
            font=("Arial", 12),
            bg=self.bg_color,
            fg=self.text_color,
            width=15,
            anchor="w"
        ).pack(side="left")
        
        self.marks_entry = tk.Entry(
            marks_frame,
            font=("Arial", 12),
            bg=self.sidebar_color,
            fg=self.text_color,
            relief="flat"
        )
        self.marks_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Add button
        add_btn = tk.Button(
            input_frame,
            text="➕ Add Subject",
            font=("Arial", 12, "bold"),
            bg=self.accent_color,
            fg=self.text_color,
            relief="raised",
            bd=2,
            pady=8,
            cursor="hand2",
            command=self.add_subject
        )
        add_btn.pack(fill="x", pady=10)
    
    def create_results_section(self, parent):
        """Create the results display section"""
        # Subjects list
        list_frame = tk.Frame(parent, bg=self.bg_color)
        list_frame.pack(fill="both", expand=True, padx=20, pady=5)
        
        tk.Label(
            list_frame,
            text="Subjects & Marks:",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w")
        
        # Treeview for subjects
        tree_frame = tk.Frame(list_frame, bg=self.bg_color)
        tree_frame.pack(fill="both", expand=True, pady=5)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(tree_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.subjects_tree = ttk.Treeview(
            tree_frame,
            columns=("Subject", "Marks", "Grade"),
            show="headings",
            height=6,
            style="Custom.Treeview"
        )
        self.subjects_tree.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.subjects_tree.yview)
        
        self.subjects_tree.heading("Subject", text="Subject")
        self.subjects_tree.heading("Marks", text="Marks")
        self.subjects_tree.heading("Grade", text="Grade")
        
        self.subjects_tree.column("Subject", width=200)
        self.subjects_tree.column("Marks", width=100)
        self.subjects_tree.column("Grade", width=80)
        
        # Configure treeview colors
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Custom.Treeview", 
                       background=self.sidebar_color,
                       foreground=self.text_color,
                       fieldbackground=self.sidebar_color,
                       rowheight=30)
        style.configure("Custom.Treeview.Heading",
                       background=self.accent_color,
                       foreground=self.text_color,
                       font=("Arial", 10, "bold"))
        
        # Statistics section
        stats_frame = tk.Frame(parent, bg=self.bg_color)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(
            stats_frame,
            text="Statistics:",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w")
        
        # Stats labels
        stats_grid = tk.Frame(stats_frame, bg=self.bg_color)
        stats_grid.pack(fill="x", pady=5)
        
        # Average
        self.avg_label = tk.Label(
            stats_grid,
            text="Average: 0.0",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.text_color,
            width=20,
            anchor="w"
        )
        self.avg_label.grid(row=0, column=0, padx=5)
        
        # Highest
        self.high_label = tk.Label(
            stats_grid,
            text="Highest: -",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.success_color,
            width=20,
            anchor="w"
        )
        self.high_label.grid(row=0, column=1, padx=5)
        
        # Lowest
        self.low_label = tk.Label(
            stats_grid,
            text="Lowest: -",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.danger_color,
            width=20,
            anchor="w"
        )
        self.low_label.grid(row=0, column=2, padx=5)
        
        # Pass/Fail status
        self.status_label = tk.Label(
            stats_grid,
            text="Status: -",
            font=("Arial", 11, "bold"),
            bg=self.bg_color,
            fg=self.text_color,
            width=20,
            anchor="w"
        )
        self.status_label.grid(row=1, column=0, padx=5, pady=5)
        
        # Total subjects
        self.total_label = tk.Label(
            stats_grid,
            text="Total Subjects: 0",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.text_color,
            width=20,
            anchor="w"
        )
        self.total_label.grid(row=1, column=1, padx=5, pady=5)
        
        # Total marks
        self.total_marks_label = tk.Label(
            stats_grid,
            text="Total Marks: 0",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.text_color,
            width=20,
            anchor="w"
        )
        self.total_marks_label.grid(row=1, column=2, padx=5, pady=5)
    
    def create_action_buttons(self, parent):
        """Create action buttons"""
        btn_frame = tk.Frame(parent, bg=self.bg_color)
        btn_frame.pack(fill="x", padx=20, pady=15)
        
        # Calculate button
        calc_btn = tk.Button(
            btn_frame,
            text="📈 Calculate Results",
            font=("Arial", 12, "bold"),
            bg=self.success_color,
            fg=self.bg_color,
            relief="raised",
            bd=2,
            pady=8,
            padx=15,
            cursor="hand2",
            command=self.calculate_results
        )
        calc_btn.pack(side="left", padx=5)
        
        # Save button
        save_btn = tk.Button(
            btn_frame,
            text="💾 Save to File",
            font=("Arial", 12, "bold"),
            bg=self.accent_color,
            fg=self.text_color,
            relief="raised",
            bd=2,
            pady=8,
            padx=15,
            cursor="hand2",
            command=self.save_to_file
        )
        save_btn.pack(side="left", padx=5)
        
        # Clear button
        clear_btn = tk.Button(
            btn_frame,
            text="🗑 Clear All",
            font=("Arial", 12),
            bg=self.danger_color,
            fg=self.text_color,
            relief="raised",
            bd=2,
            pady=8,
            padx=15,
            cursor="hand2",
            command=self.clear_all
        )
        clear_btn.pack(side="right", padx=5)
    
    def add_subject(self):
        """Add a subject with marks"""
        subject = self.subject_entry.get().strip()
        marks_text = self.marks_entry.get().strip()
        
        if not subject:
            messagebox.showwarning("Warning", "Please enter a subject name.")
            return
        
        if not marks_text:
            messagebox.showwarning("Warning", "Please enter marks.")
            return
        
        try:
            marks = float(marks_text)
            if marks < 0 or marks > 100:
                messagebox.showwarning("Warning", "Marks must be between 0 and 100.")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for marks.")
            return
        
        # Get grade letter
        grade = self.get_grade_letter(marks)
        
        # Add to subjects list
        self.subjects.append({"subject": subject, "marks": marks, "grade": grade})
        
        # Add to treeview
        self.subjects_tree.insert("", "end", values=(subject, f"{marks:.1f}", grade))
        
        # Clear inputs
        self.subject_entry.delete(0, tk.END)
        self.marks_entry.delete(0, tk.END)
        self.subject_entry.focus()
        
        # Update stats
        self.update_statistics()
    
    def get_grade_letter(self, marks):
        """Get grade letter based on marks"""
        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 50:
            return "D"
        else:
            return "F"
    
    def update_statistics(self):
        """Update statistics display"""
        if not self.subjects:
            self.avg_label.config(text="Average: 0.0")
            self.high_label.config(text="Highest: -")
            self.low_label.config(text="Lowest: -")
            self.status_label.config(text="Status: -")
            self.total_label.config(text="Total Subjects: 0")
            self.total_marks_label.config(text="Total Marks: 0")
            return
        
        # Calculate statistics
        total_marks = sum(s["marks"] for s in self.subjects)
        average = total_marks / len(self.subjects)
        
        highest = max(self.subjects, key=lambda x: x["marks"])
        lowest = min(self.subjects, key=lambda x: x["marks"])
        
        # Pass/Fail (pass if all subjects >= 50)
        passing = all(s["marks"] >= 50 for s in self.subjects)
        status = "✅ Pass" if passing else "❌ Fail"
        
        # Update labels
        self.avg_label.config(text=f"Average: {average:.2f}")
        self.high_label.config(text=f"Highest: {highest['subject']} ({highest['marks']:.1f})")
        self.low_label.config(text=f"Lowest: {lowest['subject']} ({lowest['marks']:.1f})")
        self.status_label.config(text=f"Status: {status}")
        self.total_label.config(text=f"Total Subjects: {len(self.subjects)}")
        self.total_marks_label.config(text=f"Total Marks: {total_marks:.1f}")
        
        # Color the status
        if passing:
            self.status_label.config(fg=self.success_color)
        else:
            self.status_label.config(fg=self.danger_color)
    
    def calculate_results(self):
        """Calculate and display final results"""
        if not self.subjects:
            messagebox.showwarning("Warning", "No subjects added yet.")
            return
        
        # Calculate final results
        total_marks = sum(s["marks"] for s in self.subjects)
        average = total_marks / len(self.subjects)
        
        highest = max(self.subjects, key=lambda x: x["marks"])
        lowest = min(self.subjects, key=lambda x: x["marks"])
        
        passing = all(s["marks"] >= 50 for s in self.subjects)
        
        # Store results
        self.results = {
            "average": average,
            "highest": highest,
            "lowest": lowest,
            "passing": passing,
            "total_marks": total_marks,
            "subjects": self.subjects
        }
        
        # Show result message
        grade = self.get_grade_letter(average)
        status = "PASS" if passing else "FAIL"
        
        messagebox.showinfo(
            "📊 Results",
            f"Average: {average:.2f} ({grade})\n"
            f"Status: {status}\n"
            f"Highest: {highest['subject']} - {highest['marks']:.1f}\n"
            f"Lowest: {lowest['subject']} - {lowest['marks']:.1f}"
        )
    
    def save_to_file(self):
        """Save results to file"""
        if not self.subjects:
            messagebox.showwarning("Warning", "No data to save.")
            return
        
        # Ask for file location
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=f"grade_results_{datetime.now().strftime('%Y%m%d')}"
        )
        
        if not file_path:
            return
        
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("=" * 50 + "\n")
                f.write("       STUDENT GRADE CALCULATOR RESULTS\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                f.write("-" * 50 + "\n")
                f.write("SUBJECTS AND MARKS\n")
                f.write("-" * 50 + "\n")
                
                for s in self.subjects:
                    f.write(f"{s['subject']:20} : {s['marks']:6.1f}  Grade: {s['grade']}\n")
                
                f.write("-" * 50 + "\n")
                f.write("STATISTICS\n")
                f.write("-" * 50 + "\n")
                
                total_marks = sum(s["marks"] for s in self.subjects)
                average = total_marks / len(self.subjects)
                highest = max(self.subjects, key=lambda x: x["marks"])
                lowest = min(self.subjects, key=lambda x: x["marks"])
                passing = all(s["marks"] >= 50 for s in self.subjects)
                
                f.write(f"Total Subjects    : {len(self.subjects)}\n")
                f.write(f"Total Marks       : {total_marks:.1f}\n")
                f.write(f"Average           : {average:.2f}\n")
                f.write(f"Grade             : {self.get_grade_letter(average)}\n")
                f.write(f"Highest           : {highest['subject']} ({highest['marks']:.1f})\n")
                f.write(f"Lowest            : {lowest['subject']} ({lowest['marks']:.1f})\n")
                f.write(f"Status            : {'PASS' if passing else 'FAIL'}\n")
                
                f.write("=" * 50 + "\n")
            
            messagebox.showinfo("Success", f"Results saved to:\n{file_path}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {e}")
    
    def clear_all(self):
        """Clear all data"""
        if not self.subjects:
            return
        
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to clear all data?")
        if confirm:
            self.subjects = []
            self.results = []
            
            # Clear treeview
            for item in self.subjects_tree.get_children():
                self.subjects_tree.delete(item)
            
            # Clear inputs
            self.subject_entry.delete(0, tk.END)
            self.marks_entry.delete(0, tk.END)
            
            # Reset statistics
            self.update_statistics()
            
            messagebox.showinfo("Cleared", "All data has been cleared.")


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = StudentGradeCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()