<!-- SUMMONIQ-OSS-HEADER:START -->
<div align="center">

  <h1>Pagelet</h1>
  <p>Minimal macOS browser frame app for floating web windows, quick actions, and authentication workflows.</p>

  <p>
    <a href="https://github.com/SummonIQ/pagelet"><img alt="Repository" src="https://img.shields.io/badge/github-SummonIQ%2Fpagelet-24292f?logo=github"></a>
    <a href="https://unlicense.org/"><img alt="License: Unlicense" src="https://img.shields.io/badge/license-Unlicense-blue.svg"></a>
  </p>

</div>

---
<!-- SUMMONIQ-OSS-HEADER:END -->

# 🌐 Pagelet - Modern Browser Frames

A modern Mac application built with PyQt that creates minimal browser frames with enhanced authentication support. Perfect for creating floating browser windows with YouTube login support and staying on top of other applications.

## ✨ New Features (v2.0)

- **🔐 Enhanced Authentication**: Improved YouTube/Google login support with WebAuthn compatibility
- **🎨 Modern Dark UI**: Beautiful dark theme with visual feedback and modern styling
- **📱 Smart URL Detection**: Intelligent clipboard integration and URL handling
- **🔍 Zoom Controls**: Zoom in/out and reset functionality with keyboard shortcuts
- **⚙️ Desktop User Agent**: Desktop-class browsing experience for better site compatibility
- **📺 YouTube Login Help**: Built-in solutions for passkey authentication issues
- **🚀 Quick Actions**: Toolbar with instant access to popular sites

## Core Features

- **Minimal Browser Frames**: Create browser windows with no navigation controls, just the web content
- **Modern Menu System**: Organized menus with emoji icons and logical grouping
- **Resizable Frames**: Resize frames with visual status bar and resize grip
- **Stay On Top**: Toggle frames to stay on top of other windows with visual indicators
- **Multiple Frames**: Create and manage multiple browser frames simultaneously
- **Enhanced Keyboard Shortcuts**: Comprehensive keyboard control system

## Installation

1. Make sure you have Python 3 and pip3 installed on your Mac
2. Install the required dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```

## 🚀 YouTube Authentication Solutions

If you encounter passkey authentication issues with YouTube:

1. **Use Password Instead**: Look for "Use password instead" or "Other options" when prompted for passkey
2. **Phone Number Login**: Try "Sign in with phone number" option instead of email
3. **Alternative URLs**: Use the built-in quick actions:
   - YouTube TV (`youtube.com/tv`) - Often has simpler auth
   - Mobile YouTube (`m.youtube.com`) - Different login flow
4. **Desktop Browser First**: Login in Safari/Chrome first, then the session may carry over
5. **App Passwords**: Generate app-specific passwords in Google Account settings

## Usage

1. Run the enhanced application:
   ```bash
   python3 browser_frame_app.py
   ```

2. **Quick Start**: Use the main window's quick action buttons:
   - **🆕 Create New Frame**: Opens with URL dialog
   - **📺 Open YouTube**: Direct YouTube access with auth help
   - **Toolbar Shortcuts**: Instant access to Google, Twitter, YouTube

3. **Modern Menu System**:
   - **📁 File**: New frames and session management
   - **🧭 Navigate**: URL setting, clipboard integration, reload
   - **👁️ View**: Stay on top, zoom controls
   - **🔧 Tools**: YouTube login help, settings
   - **❓ Help**: Shortcuts and about information

4. **Enhanced Frame Features**:
   - **Status Bar**: Shows current URL and quick controls
   - **Visual Feedback**: Loading states and error indicators
   - **Right-click Context Menu**: Quick access to all frame functions
   - **Smart Resize Grip**: Modern, responsive resizing

## ⌨️ Keyboard Shortcuts

### Frame Management
- `Cmd+N`: Create new frame
- `Cmd+Shift+N`: New frame with URL dialog
- `Cmd+Shift+W`: Close all frames

### Navigation
- `Cmd+L`: Set URL for active frame (modern dialog)
- `Cmd+Shift+L`: Set URL from clipboard
- `Cmd+R` / `F5`: Reload active frame

### View Controls
- `Cmd+T`: Toggle stay on top for active frame
- `Cmd++`: Zoom in active frame
- `Cmd+-`: Zoom out active frame  
- `Cmd+0`: Reset zoom to 100%

### Settings
- `Cmd+,`: Open settings dialog

## Requirements

- macOS 10.14+
- Python 3.7+
- PyQt5 with WebEngine support
- Modern macOS with proper authentication keychain access

Install via pip:
```bash
pip3 install PyQt5==5.15.11 PyQtWebEngine==5.15.7
```

For the macOS WebKit variant (optional):
- pyobjc framework packages (see requirements.txt)

## 🔧 Technical Notes

- **Enhanced Authentication**: Desktop user agent and WebEngine settings optimized for modern auth flows
- **Dark Theme**: System-aware modern styling with consistent visual feedback
- **Memory Management**: Proper cleanup of web views and frame resources
- **High DPI Support**: Optimized for Retina displays and modern macOS
- **Session Persistence**: Cookies and local storage enabled for login sessions

## 🌟 What's New in v2.0

- **Modern UI Redesign**: Complete visual overhaul with dark theme and intuitive controls
- **YouTube Authentication**: Specific solutions for Google/YouTube passkey issues
- **Smart Features**: URL detection, clipboard integration, zoom controls
- **Enhanced Menus**: Organized menu structure with visual icons and better shortcuts
- **Status Feedback**: Real-time URL display and loading states
- **Quick Actions**: Toolbar and shortcuts for instant access to popular sites

## WebKit Variant (macOS-native)

For advanced element extraction features:

```bash
python3 browser_frame_webkit.py
```

Features:
- Native macOS WebKit rendering
- Element extraction and isolation (Cmd+E)
- Enhanced performance on Apple Silicon
- System-level authentication integration

## 🐛 Troubleshooting

**YouTube Login Issues:**
1. Use the built-in YouTube Login Help (Tools menu)
2. Try alternative YouTube URLs (TV, mobile versions)
3. Clear browser data and retry
4. Use phone number login instead of email

**Frame Not Responding:**
1. Check if frame is still in memory (frame counter in main window)
2. Use Cmd+R to reload
3. Close and recreate frame if needed

**High CPU Usage:**
1. Close unused frames
2. Check for auto-playing videos
3. Use zoom reset (Cmd+0) if page is heavily zoomed
