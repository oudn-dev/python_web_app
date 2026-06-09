# Digital Clock Application

This is a simple digital clock application built with Python (using `pywebview`) and web technologies (HTML, CSS, JavaScript).

## Features

- Displays current time (hours, minutes, seconds, and day of the week).
- Real-time updates every second.
- Supports different animation effects for time changes.
- Supports dark and light themes.
- Reflection effect for the clock display.
- **In-app Menu**: Access animation, theme, and exit options via a collapsible menu.
- **Responsive Menu**: Menu adapts to window size and includes custom scrollbars for better aesthetics.

## File and Folder Structure

- `clock_app.py`: The main application script that creates and manages the webview window, and exposes Python functions to JavaScript.
- `static/`: This folder contains all web assets.
  - `index.html`: The HTML file defining the clock's user interface, menu structure, and JavaScript logic.
  - `style.css`: The CSS file for styling the clock, themes, and menu, including custom scrollbar styles.
  - `image.png`: Application icon (if used).
- `app.spec`: PyInstaller specification file for building the executable.

## How to Run

1.  **Install Dependencies:**
    ```bash
    pip install pywebview Pillow
    ```

2.  **Run the Application:**
    ```bash
    python clock_app.py
    ```

## How to Build (Executable)

To create a standalone executable using PyInstaller:

1.  **Install PyInstaller:**
    ```bash
    pip install pyinstaller
    ```

2.  **Build the Executable:**
    ```bash
    pyinstaller app.spec
    ```
    The executable will be found in the `dist/` directory.

## Development Notes

- The application window will appear directly upon execution.
- Closing the window (via the title bar's close button or the in-app menu's Exit option) will terminate the application.
- The application no longer uses a system tray icon.
