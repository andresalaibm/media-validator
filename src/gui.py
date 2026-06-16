"""
GUI Module for Media Validator
Modern graphical interface with drag-and-drop support for audio and video files.
"""

import os
import sys
import threading
import csv
import json
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD

from audio_validator import MediaValidator, ValidationResult


class MediaValidatorGUI:
    """Main GUI application for media validation."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Media Validator - Audio & Video")
        self.root.geometry("900x950")
        self.root.resizable(True, True)
        
        # Set app icon and styling
        try:
            # Try to set a nice background color
            self.root.configure(bg='#f0f0f0')
        except:
            pass
        
        # Initialize validator as None (will be created after GUI is ready)
        self.validator = None
        self.ffmpeg_error = None
        
        # Store validation results for batch processing
        self.validation_results = []
        
        # Configure styles
        self._configure_styles()
        
        # Create GUI components
        self._create_widgets()
        
        # Configure drag and drop
        self._configure_drag_drop()
        
        # Try to initialize validator after GUI is ready
        self._initialize_validator()
    
    def _configure_styles(self):
        """Configure ttk styles for modern appearance."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors - Modern palette
        self.color_pass = '#10b981'  # Green
        self.color_fail = '#ef4444'  # Red
        self.color_warning = '#f59e0b'  # Orange
        self.color_bg = '#f9fafb'
        self.color_primary = '#3b82f6'  # Blue
        self.color_secondary = '#6366f1'  # Indigo
        
        # Button styles
        style.configure('Primary.TButton', 
                       font=('Segoe UI', 10, 'bold'),
                       padding=10)
        
        style.configure('Success.TLabel',
                       foreground=self.color_pass,
                       font=('Segoe UI', 10, 'bold'))
        
        style.configure('Danger.TLabel',
                       foreground=self.color_fail,
                       font=('Segoe UI', 10, 'bold'))
    
    def _create_widgets(self):
        """Create all GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        # Title with emoji
        title_label = ttk.Label(main_frame,
                               text="🎬 Media Validator",
                               font=('Segoe UI', 24, 'bold'))
        title_label.grid(row=0, column=0, pady=(0, 5))
        
        subtitle_label = ttk.Label(main_frame,
                                   text="Validate audio (WAV, MP3) and video (MOV, MP4) files",
                                   font=('Segoe UI', 11))
        subtitle_label.grid(row=1, column=0, pady=(0, 5))
        
        # Supported formats info
        formats_label = ttk.Label(main_frame,
                                 text="Supported: WAV • MP3 • MOV • MP4",
                                 font=('Segoe UI', 9),
                                 foreground='#6b7280')
        formats_label.grid(row=2, column=0, pady=(0, 20))
        
        # Drag and drop area - More modern design
        self.drop_frame = tk.Frame(main_frame,
                                   bg='#dbeafe',
                                   relief=tk.FLAT,
                                   borderwidth=3,
                                   highlightbackground='#3b82f6',
                                   highlightthickness=2,
                                   height=180)
        self.drop_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        self.drop_frame.grid_propagate(False)
        
        # Drop zone content
        drop_icon = tk.Label(self.drop_frame,
                            text="📁",
                            font=('Segoe UI', 48),
                            bg='#dbeafe',
                            fg='#3b82f6')
        drop_icon.pack(pady=(20, 5))
        
        drop_label = tk.Label(self.drop_frame,
                             text="Drag & Drop Media Files Here",
                             font=('Segoe UI', 14, 'bold'),
                             bg='#dbeafe',
                             fg='#1e40af')
        drop_label.pack()
        
        drop_sublabel = tk.Label(self.drop_frame,
                                text="or click the button below",
                                font=('Segoe UI', 10),
                                bg='#dbeafe',
                                fg='#6b7280')
        drop_sublabel.pack(pady=(2, 0))
        
        # Select file button - Larger and more prominent
        self.select_button = ttk.Button(main_frame,
                               text="📂 Select Media File(s)",
                               command=self._select_files,
                               style='Primary.TButton')
        self.select_button.grid(row=4, column=0, pady=(0, 20))
        
        # Progress bar with modern styling and percentage
        self.progress_var = tk.DoubleVar()
        progress_frame = ttk.Frame(main_frame)
        progress_frame.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        progress_frame.columnconfigure(0, weight=1)
        
        # Progress bar container with percentage label
        progress_container = ttk.Frame(progress_frame)
        progress_container.grid(row=0, column=0, sticky=(tk.W, tk.E))
        progress_container.columnconfigure(0, weight=1)
        
        self.progress_bar = ttk.Progressbar(progress_container,
                                           variable=self.progress_var,
                                           maximum=100,
                                           mode='determinate',
                                           length=400)
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Percentage label next to progress bar
        self.progress_percentage_label = ttk.Label(progress_container,
                                                   text="0%",
                                                   font=('Segoe UI', 10, 'bold'),
                                                   foreground='#3b82f6',
                                                   width=6)
        self.progress_percentage_label.grid(row=0, column=1)
        
        # Status label with icon (more detailed)
        self.status_label = ttk.Label(main_frame,
                                     text="✓ Ready to validate files",
                                     font=('Segoe UI', 10))
        self.status_label.grid(row=6, column=0, pady=(0, 20))
        
        # Results frame with better styling
        results_frame = ttk.LabelFrame(main_frame,
                                      text="📊 Validation Results",
                                      padding="15")
        results_frame.grid(row=7, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Results text with scrollbar
        text_frame = ttk.Frame(results_frame)
        text_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        
        self.results_text = tk.Text(text_frame,
                                   height=22,
                                   width=80,
                                   font=('Consolas', 10),
                                   wrap=tk.WORD,
                                   bg='#ffffff',
                                   relief=tk.FLAT,
                                   borderwidth=0,
                                   padx=10,
                                   pady=10)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(text_frame,
                                 orient=tk.VERTICAL,
                                 command=self.results_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.results_text.config(yscrollcommand=scrollbar.set)
        
        # Configure text tags for colored output with modern colors
        self.results_text.tag_configure('pass', foreground=self.color_pass, font=('Consolas', 10, 'bold'))
        self.results_text.tag_configure('fail', foreground=self.color_fail, font=('Consolas', 10, 'bold'))
        self.results_text.tag_configure('warning', foreground=self.color_warning, font=('Consolas', 10, 'bold'))
        self.results_text.tag_configure('header', font=('Consolas', 11, 'bold'))
        self.results_text.tag_configure('result', font=('Consolas', 12, 'bold'))
        self.results_text.tag_configure('video', foreground=self.color_secondary, font=('Consolas', 10, 'italic'))
        
        # Export buttons frame with icons
        export_frame = ttk.Frame(main_frame)
        export_frame.grid(row=8, column=0, pady=(10, 0))
        
        ttk.Button(export_frame,
                  text="💾 Export CSV",
                  command=self._export_csv).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(export_frame,
                  text="📄 Export JSON",
                  command=self._export_json).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(export_frame,
                  text="🗑️ Clear Results",
                  command=self._clear_results).pack(side=tk.LEFT, padx=5)
        
        # Configure main frame row weights
        main_frame.rowconfigure(7, weight=1)
    
    def _configure_drag_drop(self):
        """Configure drag and drop functionality."""
        self.drop_frame.drop_target_register(DND_FILES)
        self.drop_frame.dnd_bind('<<Drop>>', self._on_drop)
    
    def _initialize_validator(self):
        """
        Initialize the MediaValidator with proper error handling.
        Shows user-friendly error dialog if FFmpeg is not found.
        """
        try:
            self.validator = MediaValidator()
            self.ffmpeg_error = None
            self._update_status("✓ Ready to validate files")
        except RuntimeError as e:
            self.ffmpeg_error = str(e)
            self.validator = None
            
            # Show error dialog with instructions
            error_msg = (
                "⚠️ FFmpeg Not Found\n\n"
                "Media Validator requires FFmpeg to analyze audio and video files.\n\n"
                "Installation Instructions:\n\n"
                "macOS:\n"
                "  1. Open Terminal\n"
                "  2. Install Homebrew (if not installed):\n"
                "     /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"\n"
                "  3. Install FFmpeg:\n"
                "     brew install ffmpeg\n"
                "  4. Restart this application\n\n"
                "Windows:\n"
                "  1. Download FFmpeg from: https://ffmpeg.org/download.html\n"
                "  2. Extract to C:\\ffmpeg\n"
                "  3. Add C:\\ffmpeg\\bin to System PATH\n"
                "  4. Restart this application\n\n"
                "After installing FFmpeg, click 'Retry' or restart the application."
            )
            
            # Create custom dialog with Retry button
            dialog = tk.Toplevel(self.root)
            dialog.title("FFmpeg Required")
            dialog.geometry("600x500")
            dialog.resizable(False, False)
            dialog.transient(self.root)
            dialog.grab_set()
            
            # Center the dialog
            dialog.update_idletasks()
            x = (dialog.winfo_screenwidth() // 2) - (600 // 2)
            y = (dialog.winfo_screenheight() // 2) - (500 // 2)
            dialog.geometry(f"600x500+{x}+{y}")
            
            # Error message
            msg_frame = ttk.Frame(dialog, padding="20")
            msg_frame.pack(fill=tk.BOTH, expand=True)
            
            msg_text = tk.Text(msg_frame, wrap=tk.WORD, font=('Segoe UI', 10),
                              relief=tk.FLAT, bg='#f9fafb')
            msg_text.pack(fill=tk.BOTH, expand=True)
            msg_text.insert(1.0, error_msg)
            msg_text.config(state=tk.DISABLED)
            
            # Buttons
            btn_frame = ttk.Frame(dialog, padding="20")
            btn_frame.pack(fill=tk.X)
            
            def retry():
                dialog.destroy()
                self._initialize_validator()
            
            def close_app():
                dialog.destroy()
                self.root.quit()
            
            retry_btn = ttk.Button(btn_frame, text="🔄 Retry", command=retry,
                                  style='Primary.TButton')
            retry_btn.pack(side=tk.LEFT, padx=5)
            
            close_btn = ttk.Button(btn_frame, text="❌ Close Application", command=close_app)
            close_btn.pack(side=tk.RIGHT, padx=5)
            
            # Update status
            self._update_status("⚠️ FFmpeg not found - Please install FFmpeg to continue")
            
            # Disable validation buttons
            self.select_button.config(state=tk.DISABLED)
    
    def _on_drop(self, event):
        """Handle file drop event."""
        # Parse dropped files
        files = self._parse_drop_files(event.data)
        
        # Filter supported media files
        media_files = [f for f in files if f.lower().endswith(('.wav', '.mp3', '.mov', '.mp4'))]
        
        if not media_files:
            messagebox.showwarning("No Media Files",
                                  "Please drop supported media files:\nWAV, MP3, MOV, or MP4")
            return
        
        # Validate files
        self._validate_files(media_files)
    
    def _parse_drop_files(self, data):
        """Parse file paths from drop event data."""
        # Handle different formats of dropped data
        files = []
        
        # Remove curly braces and split by spaces
        data = data.strip('{}')
        
        # Split considering paths with spaces
        parts = []
        current = []
        in_braces = False
        
        for char in data:
            if char == '{':
                in_braces = True
                current = []
            elif char == '}':
                in_braces = False
                if current:
                    parts.append(''.join(current))
                current = []
            elif char == ' ' and not in_braces:
                if current:
                    parts.append(''.join(current))
                current = []
            else:
                current.append(char)
        
        if current:
            parts.append(''.join(current))
        
        return parts
    
    def _select_files(self):
        """Open file dialog to select media files."""
        files = filedialog.askopenfilenames(
            title="Select Media Files",
            filetypes=[
                ("All Media", "*.wav *.mp3 *.mov *.mp4"),
                ("Audio files", "*.wav *.mp3"),
                ("Video files", "*.mov *.mp4"),
                ("All files", "*.*")
            ]
        )
        
        if files:
            self._validate_files(list(files))
    
    def _validate_files(self, file_paths):
        """
        Validate multiple audio files.
        Runs validation in a separate thread to keep GUI responsive.
        """
        # Check if validator is initialized
        if self.validator is None:
            messagebox.showerror(
                "FFmpeg Not Available",
                "Cannot validate files because FFmpeg is not installed.\n\n"
                "Please install FFmpeg and restart the application."
            )
            return
        
        # Clear previous results
        self.validation_results = []
        
        # Disable buttons during validation
        self._set_ui_state(False)
        
        # Run validation in separate thread
        thread = threading.Thread(target=self._validation_worker, args=(file_paths,))
        thread.daemon = True
        thread.start()
    
    def _validation_worker(self, file_paths):
        """Worker thread for file validation with detailed progress per file (0-100%)."""
        total_files = len(file_paths)
        
        for idx, file_path in enumerate(file_paths):
            file_name = os.path.basename(file_path)
            
            # Reset progress to 0% for each new file
            self.root.after(0, self._update_progress, 0)
            self.root.after(0, self._update_status,
                          f"🎬 [{idx + 1}/{total_files}] Iniciando validação: {file_name}")
            
            # Create progress callback for this file
            def progress_callback(percent, message):
                self.root.after(0, self._update_progress, percent)
                self.root.after(0, self._update_status,
                              f"[{idx + 1}/{total_files}] {message}")
            
            # Validate file with progress callback
            result = self.validator.validate_file(file_path, progress_callback=progress_callback)
            self.validation_results.append(result)
            
            # Display result
            self.root.after(0, self._display_result, result, idx == 0)
            
            # Complete this file (100%)
            self.root.after(0, self._update_progress, 100)
            self.root.after(0, self._update_status,
                          f"✅ [{idx + 1}/{total_files}] Concluído: {file_name}")
        
        # Validation complete
        self.root.after(0, self._validation_complete)
    
    def _update_status(self, message):
        """Update status label."""
        self.status_label.config(text=message)
    
    def _update_progress(self, value):
        """Update progress bar and percentage label."""
        self.progress_var.set(value)
        # Update percentage label with color coding
        percentage = int(value)
        self.progress_percentage_label.config(text=f"{percentage}%")
        
        # Color code based on progress
        if percentage < 30:
            color = '#ef4444'  # Red for starting
        elif percentage < 70:
            color = '#f59e0b'  # Orange for in progress
        else:
            color = '#10b981'  # Green for almost done
        
        self.progress_percentage_label.config(foreground=color)
    
    def _display_result(self, result: ValidationResult, clear_first=False):
        """Display validation result in the text widget."""
        if clear_first:
            self.results_text.delete(1.0, tk.END)
        
        # Add separator if not first result
        if not clear_first:
            self.results_text.insert(tk.END, "\n" + "="*70 + "\n\n")
        
        # File name and type
        self.results_text.insert(tk.END, f"File: ", 'header')
        self.results_text.insert(tk.END, f"{result.file_name}\n")
        
        # Show file type with video indicator
        self.results_text.insert(tk.END, f"Type: {result.file_type}")
        if result.is_video:
            self.results_text.insert(tk.END, " (video - audio extracted)", 'video')
        self.results_text.insert(tk.END, "\n")
        
        if result.error_message:
            self.results_text.insert(tk.END, f"❌ ERROR: {result.error_message}\n", 'fail')
            return
        
        # Duration
        self.results_text.insert(tk.END, f"Duration: {result.duration:.2f} seconds\n\n")
        
        # Channels
        self._insert_validation_line("Channels", result.channels_pass, 
                                     f"{result.channels} {'channel' if result.channels == 1 else 'channels'}")
        
        # Sample Rate
        self._insert_validation_line("Sample Rate", result.sample_rate_pass,
                                     f"{result.sample_rate} Hz")
        
        # Bit Depth
        self._insert_validation_line("Bit Depth", result.bit_depth_pass,
                                     f"{result.bit_depth}-bit")
        
        # Integrated Loudness
        self._insert_validation_line("Integrated Loudness", result.loudness_pass,
                                     f"{result.integrated_loudness:.1f} LUFS")
        
        # True Peak
        self._insert_validation_line("True Peak", result.true_peak_pass,
                                     f"{result.true_peak:.1f} dBTP")
        
        # Loudness Range (informational only)
        self.results_text.insert(tk.END, f"Loudness Range: {result.loudness_range:.1f} LU\n\n")
        
        # Final Result
        self.results_text.insert(tk.END, "FINAL RESULT: ", 'result')
        tag = 'pass' if result.final_result == 'PASS' else 'fail'
        self.results_text.insert(tk.END, f"{result.final_result}\n", tag)
        
        # Auto-scroll to bottom
        self.results_text.see(tk.END)
    
    def _insert_validation_line(self, label, passed, value):
        """Insert a validation line with colored PASS/FAIL indicator."""
        status = "PASS" if passed else "FAIL"
        tag = 'pass' if passed else 'fail'
        
        self.results_text.insert(tk.END, f"{label}: ")
        self.results_text.insert(tk.END, status, tag)
        self.results_text.insert(tk.END, f" ({value})\n")
    
    def _validation_complete(self):
        """Called when validation is complete."""
        passed = sum(1 for r in self.validation_results if r.final_result == "PASS")
        total = len(self.validation_results)
        self._update_status(f"✓ Complete! {passed}/{total} file(s) passed validation")
        self._update_progress(0)
        self._set_ui_state(True)
    
    def _set_ui_state(self, enabled):
        """Enable or disable UI elements."""
        state = tk.NORMAL if enabled else tk.DISABLED
        # This is a simplified version; in production, you'd track all buttons
    
    def _export_csv(self):
        """Export validation results to CSV file."""
        if not self.validation_results:
            messagebox.showinfo("No Results", "No validation results to export.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"validation_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        
        if not file_path:
            return
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'file_name', 'file_type', 'is_video', 'duration', 'channels', 'channels_pass',
                    'sample_rate', 'sample_rate_pass', 'bit_depth', 'bit_depth_pass',
                    'integrated_loudness', 'loudness_pass', 'true_peak', 'true_peak_pass',
                    'true_peak_warning', 'loudness_range', 'final_result', 'error_message'
                ]
                
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for result in self.validation_results:
                    # Convert ValidationResult to dict using asdict from dataclasses
                    from dataclasses import asdict
                    writer.writerow(asdict(result))
            
            messagebox.showinfo("Export Successful", f"Results exported to:\n{file_path}")
        
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export CSV:\n{str(e)}")
    
    def _export_json(self):
        """Export validation results to JSON file."""
        if not self.validation_results:
            messagebox.showinfo("No Results", "No validation results to export.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=f"validation_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        if not file_path:
            return
        
        try:
            # Convert ValidationResult objects to dicts using asdict from dataclasses
            from dataclasses import asdict
            results_dict = [asdict(result) for result in self.validation_results]
            
            with open(file_path, 'w', encoding='utf-8') as jsonfile:
                json.dump(results_dict, jsonfile, indent=2)
            
            messagebox.showinfo("Export Successful", f"Results exported to:\n{file_path}")
        
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export JSON:\n{str(e)}")
    
    def _clear_results(self):
        """Clear validation results."""
        self.results_text.delete(1.0, tk.END)
        self.validation_results = []
        self._update_status("✓ Ready to validate files")


def main():
    """Main entry point for the application."""
    try:
        # Create root window with drag-and-drop support
        root = TkinterDnD.Tk()
        
        # Create application
        app = MediaValidatorGUI(root)
        
        # Start GUI event loop
        root.mainloop()
    
    except Exception as e:
        messagebox.showerror("Application Error", f"Failed to start application:\n{str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

# Made with Bob
