# SOKIDS OS - AI Assistant Instructions

SOKIDS OS is a kid-friendly operating system interface built with Python and Tkinter. This document guides AI assistants in understanding and maintaining the codebase.

## Project Overview

SOKIDS OS implements a graphical desktop environment with:
- Desktop with application icons and background
- Taskbar with clock and system controls
- Child-safe application launcher
- Parental controls and configuration system

### Core Components

1. **System Shell (`launch_sokids.py`)**
   - Main entry point and window management
   - Handles desktop, taskbar, and application launching
   - Uses `SokidsOS` class for core UI
   - Uses `SokidsShell` class for command processing

2. **Configuration System (`src/config_manager.py`)**
   - Manages user settings and parental controls
   - Stores config in `data/sokids_config.json`
   - Uses `ConfigManager` class for persistence

3. **UI Components**
   - Layouts defined in `styles/layout.py`
   - Theme colors in `styles/themes.py`
   - Helper functions in `utils/helpers.py`

## Key Patterns

### Desktop Icons
Icons are created with specific attributes:
```python
{
    "name": "app_name",
    "emoji": "🎮",  # Unicode emoji as icon
    "color": "#4CAF50",  # Material design colors
    "cmd": "command_to_run"
}
```

### Configuration
Settings are stored in JSON format:
```json
{
    "theme": "default",
    "allowed_apps": ["calculator", "browser"],
    "parental_controls": true
}
```

## Project Structure
```
SOKIDS/
├── Img/            # Application images
├── data/           # Configuration files
├── src/            # Core system components
├── styles/         # UI layouts and themes
├── utils/          # Helper functions
└── launch_sokids.py
```

## Development Guidelines

1. **User Interface**
   - All UI elements should use theme colors from `styles/themes.py`
   - Desktop icons must include emoji and shadow effects
   - Window sizes should be responsive (use relative positioning)

2. **Child Safety**
   - All external commands must be whitelisted in config
   - URLs should be filtered through parental controls
   - Error messages should be kid-friendly

3. **Resource Management**
   - Load images using `PIL/Pillow` library
   - Use UTF-8 encoding for emoji support
   - Handle window resizing gracefully

## Common Tasks

### Adding New Applications
1. Update `data/sokids_config.json` with app details
2. Add app icon configuration to desktop setup
3. Implement command handler in `SokidsShell`

### Modifying Themes
1. Add new color scheme to `styles/themes.py`
2. Update theme selector in settings
3. Test with all UI components

### Debugging Tips
- Check `data/sokids_config.json` for configuration issues
- Verify image paths in `Img/` directory
- Monitor UTF-8 encoding for emoji display problems