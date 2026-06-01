#!/usr/bin/env python3

import tkinter as tk
from tkinter import messagebox, simpledialog
import webbrowser
import subprocess
import sys
import os


class BrowserFrame:
    """A resizable browser frame that opens URLs in the default browser"""
    
    def __init__(self, url="https://www.google.com", stay_on_top=False):
        self.url = url
        self.stay_on_top = stay_on_top
        self.window = tk.Toplevel()
        self.init_ui()
        
    def init_ui(self):
        # Set window properties
        self.window.title("Browser Frame")
        self.window.geometry("800x600+100+100")
        
        # Set stay on top if requested
        if self.stay_on_top:
            self.window.attributes('-topmost', True)
            
        # Create main frame
        main_frame = tk.Frame(self.window, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # URL display and controls
        url_frame = tk.Frame(main_frame, bg='lightgray', height=40)
        url_frame.pack(fill=tk.X, padx=2, pady=2)
        url_frame.pack_propagate(False)
        
        # URL label
        self.url_label = tk.Label(url_frame, text=f"URL: {self.url}", 
                                 bg='lightgray', anchor='w', font=('Arial', 10))
        self.url_label.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Open button
        open_btn = tk.Button(url_frame, text="Open in Browser", 
                           command=self.open_in_browser, bg='white')
        open_btn.pack(side=tk.RIGHT, padx=5, pady=5)
        
        # Content area
        content_frame = tk.Frame(main_frame, bg='white', relief=tk.SUNKEN, bd=2)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Instructions text
        instructions = tk.Text(content_frame, wrap=tk.WORD, bg='white', 
                             font=('Arial', 12), state=tk.DISABLED)
        instructions.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Add content to the text widget
        instructions.config(state=tk.NORMAL)
        instructions.insert(tk.END, f"Browser Frame\n\n")
        instructions.insert(tk.END, f"Current URL: {self.url}\n\n")
        instructions.insert(tk.END, "This is a minimal browser frame. ")
        instructions.insert(tk.END, "Click 'Open in Browser' to view the webpage in your default browser.\n\n")
        instructions.insert(tk.END, "Features:\n")
        instructions.insert(tk.END, "• Resize this window by dragging the edges\n")
        instructions.insert(tk.END, "• Use the menu bar to change URL or settings\n")
        instructions.insert(tk.END, f"• Stay on top: {'Enabled' if self.stay_on_top else 'Disabled'}\n")
        instructions.config(state=tk.DISABLED)
        
        # Resize grip (bottom right corner)
        self.create_resize_grip(main_frame)
        
        # Bind close event
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)
        
    def create_resize_grip(self, parent):
        """Create a resize grip in the bottom right corner"""
        grip_frame = tk.Frame(parent, bg='lightgray', height=20)
        grip_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        grip_label = tk.Label(grip_frame, text="◢", bg='lightgray', 
                            font=('Arial', 12), cursor='bottom_right_corner')
        grip_label.pack(side=tk.RIGHT, padx=2, pady=2)
        
        # Bind drag events for resizing
        grip_label.bind('<Button-1>', self.start_resize)
        grip_label.bind('<B1-Motion>', self.do_resize)
        
    def start_resize(self, event):
        """Start resize operation"""
        self.start_x = event.x_root
        self.start_y = event.y_root
        self.start_width = self.window.winfo_width()
        self.start_height = self.window.winfo_height()
        
    def do_resize(self, event):
        """Perform resize operation"""
        width = self.start_width + (event.x_root - self.start_x)
        height = self.start_height + (event.y_root - self.start_y)
        
        # Minimum size constraints
        width = max(width, 300)
        height = max(height, 200)
        
        self.window.geometry(f"{width}x{height}")
        
    def open_in_browser(self):
        """Open the URL in the default browser"""
        webbrowser.open(self.url)
        
    def set_url(self, url):
        """Set the URL of the frame"""
        self.url = url
        self.url_label.config(text=f"URL: {self.url}")
        
        # Update the content area
        for widget in self.window.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Frame):
                        for grandchild in child.winfo_children():
                            if isinstance(grandchild, tk.Text):
                                grandchild.config(state=tk.NORMAL)
                                grandchild.delete(1.0, tk.END)
                                grandchild.insert(tk.END, f"Browser Frame\n\n")
                                grandchild.insert(tk.END, f"Current URL: {self.url}\n\n")
                                grandchild.insert(tk.END, "This is a minimal browser frame. ")
                                grandchild.insert(tk.END, "Click 'Open in Browser' to view the webpage in your default browser.\n\n")
                                grandchild.insert(tk.END, "Features:\n")
                                grandchild.insert(tk.END, "• Resize this window by dragging the edges\n")
                                grandchild.insert(tk.END, "• Use the menu bar to change URL or settings\n")
                                grandchild.insert(tk.END, f"• Stay on top: {'Enabled' if self.stay_on_top else 'Disabled'}\n")
                                grandchild.config(state=tk.DISABLED)
                                break
        
    def toggle_stay_on_top(self):
        """Toggle the stay on top behavior"""
        self.stay_on_top = not self.stay_on_top
        self.window.attributes('-topmost', self.stay_on_top)
        
        # Update display
        self.set_url(self.url)  # This will refresh the content with new stay_on_top status
        
    def on_close(self):
        """Handle window close event"""
        self.window.destroy()


class BrowserFrameApp:
    """Main application window with menu bar"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.browser_frames = []
        self.init_ui()
        
    def init_ui(self):
        # Set main window properties
        self.root.title("Browser Frame Manager")
        self.root.geometry("400x200+50+50")
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create main content
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_frame, text="Browser Frame Manager", 
                              font=('Arial', 16, 'bold'), bg='white')
        title_label.pack(pady=10)
        
        # Instructions
        instructions = tk.Label(main_frame, 
                              text="Use the Frame menu to create and manage browser frames.\n\n"
                                   "Keyboard Shortcuts:\n"
                                   "⌘+N: New Frame\n"
                                   "⌘+L: Set URL\n"
                                   "⌘+T: Toggle Stay On Top\n"
                                   "⌘+Shift+W: Close All Frames",
                              font=('Arial', 11), bg='white', justify=tk.LEFT)
        instructions.pack(pady=10)
        
    def create_menu_bar(self):
        """Create the menu bar with frame management options"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Frame menu
        frame_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Frame", menu=frame_menu)
        
        frame_menu.add_command(label="New Frame", command=self.create_new_frame, 
                              accelerator="Cmd+N")
        frame_menu.add_separator()
        frame_menu.add_command(label="Set URL for Active Frame", 
                              command=self.set_url_for_active_frame, accelerator="Cmd+L")
        frame_menu.add_command(label="Toggle Stay On Top for Active Frame", 
                              command=self.toggle_stay_on_top_for_active_frame, 
                              accelerator="Cmd+T")
        frame_menu.add_separator()
        frame_menu.add_command(label="Close All Frames", command=self.close_all_frames, 
                              accelerator="Cmd+Shift+W")
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        
        # Bind keyboard shortcuts
        self.root.bind('<Command-n>', lambda e: self.create_new_frame())
        self.root.bind('<Command-l>', lambda e: self.set_url_for_active_frame())
        self.root.bind('<Command-t>', lambda e: self.toggle_stay_on_top_for_active_frame())
        self.root.bind('<Command-Shift-W>', lambda e: self.close_all_frames())
        
    def create_new_frame(self):
        """Create a new browser frame"""
        url = simpledialog.askstring("New Frame", "Enter URL:", 
                                    initialvalue="https://www.google.com")
        
        if url:
            frame = BrowserFrame(url)
            self.browser_frames.append(frame)
            
            # Override the close method to remove from our list
            original_close = frame.on_close
            def close_wrapper():
                if frame in self.browser_frames:
                    self.browser_frames.remove(frame)
                original_close()
            frame.on_close = close_wrapper
            
    def set_url_for_active_frame(self):
        """Set URL for the most recently created frame"""
        if not self.browser_frames:
            messagebox.showinfo("No Active Frame", "Please create a browser frame first.")
            return
            
        # Use the last created frame as "active"
        active_frame = self.browser_frames[-1]
        current_url = active_frame.url
        
        url = simpledialog.askstring("Set URL", "Enter URL:", initialvalue=current_url)
        
        if url:
            active_frame.set_url(url)
            
    def toggle_stay_on_top_for_active_frame(self):
        """Toggle stay on top for the most recently created frame"""
        if not self.browser_frames:
            messagebox.showinfo("No Active Frame", "Please create a browser frame first.")
            return
            
        active_frame = self.browser_frames[-1]
        active_frame.toggle_stay_on_top()
        
        status = "enabled" if active_frame.stay_on_top else "disabled"
        messagebox.showinfo("Stay On Top", f"Stay on top {status} for this frame.")
        
    def close_all_frames(self):
        """Close all browser frames"""
        for frame in self.browser_frames[:]:  # Create a copy of the list
            frame.on_close()
        self.browser_frames.clear()
        
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About Browser Frame App", 
                           "Browser Frame App v1.0\n\n"
                           "Create and manage browser frames.\n"
                           "Built with Python and tkinter.\n\n"
                           "Features:\n"
                           "• Minimal browser frames\n"
                           "• Resizable windows\n"
                           "• Stay on top option\n"
                           "• Menu bar controls\n\n"
                           "Note: This version opens URLs in your default browser.")
        
    def run(self):
        """Start the application"""
        self.root.mainloop()


def main():
    app = BrowserFrameApp()
    app.run()


if __name__ == '__main__':
    main()
