# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**替滚侠** is a Windows desktop application that simulates mouse wheel scrolling using keyboard shortcuts. This MVP tool addresses the needs of users (product managers, programmers, gamers) who have hardware mouse wheel failures or find traditional scrolling inconvenient.

### Core Functionality
- Replace physical mouse wheel scrolling with customizable keyboard shortcuts
- Support both single-step scrolling (F1 down, F2 up) and multi-step scrolling (Alt+1 for 3 steps)
- Background operation with system tray integration
- Compatible with most office applications and games
- Zero network dependencies - fully local operation

## Architecture

This is a new project in early development phase. The current structure:

```
├── docs/
│   └── mvp-prd.md           # Product requirements document
└── CLAUDE.md               # This file
```

### Planned Architecture (based on PRD)
- **Windows Desktop Application**: Likely built with:
  - Python + tkinter/PyQt for rapid prototyping
  - C#/.NET WinForms or WPF for native Windows integration
  - AutoHotkey for simple hotkey implementation
- **Input Hooking**: Global keyboard event capture to trigger scrolling
- **Window Detection**: Identify active window for targeted scrolling
- **Scroll Simulation**: Send scroll wheel events to specific windows
- **Configuration System**: JSON/YAML-based user settings

## Development Commands

*Note: Since this is a new project, build commands will be established once the technology stack is chosen.*

### Potential Technology Stack Commands

**If using Python:**
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py

# Create executable
pyinstaller --onefile --windowed main.py
```

**If using C#/.NET:**
```bash
# Build the project
dotnet build

# Run the application
dotnet run

# Publish as single executable
dotnet publish -c Release -r win-x64 --self-contained true -p:PublishSingleFile=true
```

**If using AutoHotkey:**
```bash
# Compile script
"Compiler/Ahk2Exe.exe" script.ahk

# Run script directly
autohotkey script.ahk
```

## Key Implementation Considerations

### Core Requirements
1. **Global Hotkey Registration**: Must intercept keyboard input system-wide
2. **Scroll Event Injection**: Send accurate mouse wheel messages to active windows
3. **Multi-step Scrolling**: Implement configurable scroll distance/speed
4. **Window Compatibility**: Handle different application types (browsers, games, office apps)
5. **Background Operation**: System tray icon for easy access
6. **Configuration Management**: Allow user customization of hotkeys and scroll settings

### Technical Challenges
- **Window Focus Detection**: Accurately identify the target window for scroll events
- **Game Compatibility**: Many games have input protection mechanisms
- **Performance**: Scrolling must feel as responsive as physical mouse wheel
- **Administrator Privileges**: May need elevated permissions for global hotkey hooking

### Configuration Format (Future)
```json
{
  "hotkeys": {
    "scroll_up": "F1",
    "scroll_down": "F2",
    "multi_scroll_up": "Alt+1",
    "multi_scroll_down": "Alt+2"
  },
  "scrolling": {
    "single_step": 3,
    "multi_step": 9,
    "scroll_delay": 50
  },
  "applications": {
    "blacklist": ["game.exe"],
    "custom_settings": {}
  }
}
```

## Development Workflow

1. **Initial Implementation**: Start with basic hotkey detection and scroll simulation
2. **Core Features**: Implement single and multi-step scrolling
3. **Application Compatibility**: Test across various software types
4. **User Interface**: Add system tray and configuration dialog
5. **Packaging**: Create distributable executable without installation requirements
6. **Testing**: Validate in office apps, browsers, and games

## Quality Metrics

- First-time setup should take less than 1 minute
- No noticeable delay between key press and scroll action
- 90% compatibility with common office applications and mainstream games
- Zero network connectivity requirements
- Small memory footprint (<50MB) for background operation