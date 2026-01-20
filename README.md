# SVG Renamer

A simple but powerful desktop application built with Python (Tkinter) to batch rename SVG files. It offers "Find and Replace" functionality, allowing you to clean up file names, normalize naming conventions, or prepare assets for web projects.

**Key Use Case**: This tool was primarily created to handle batch-downloaded icons from **Figma**, which often contain spaces (e.g., "Icon Name.svg"). This app lets you quickly replace those spaces with hyphens (e.g., "Icon-Name.svg") for cleaner integration into frontend projects.

## Features
- **Batch Processing**: Rename all SVGs in a folder at once.
- **Find & Replace**: Search for specific text patterns and replace them (or remove them).
- **Dry Run Mode**: Preview changes before applying them to ensure safety.
- **Custom Output**: Save renamed files to a new folder or organized logically.
- **Activity Log**: View a detailed log of all operations performed.

## Installation & Running Locally

### Prerequisites
- Python 3.x installed.

### Steps
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: The `requirements.txt` currently includes `pyinstaller` for building. The app itself relies on standard library `tkinter`.)*

3.  Run the application:
    ```bash
    python gui_app.py
    ```

## App Bundling (Building an Executable)

This project uses [PyInstaller](https://pyinstaller.org/) to package the Python script into a standalone executable that can run without installing Python.

### Build Locally
To build the application on your machine:

1.  Ensure you have installed the requirements:
    ```bash
    pip install -r requirements.txt
    ```
2.  Run the build command:
    ```bash
    pyinstaller --onefile --windowed --name="SVG Renamer" gui_app.py
    ```
    - `--onefile`: Packages everything into a single `.exe` (Windows) or executable binary (Mac/Linux).
    - `--windowed`: Suppresses the console window (useful for GUI apps).
    - `--name`: Sets the name of the output executable.

3.  The generated executable will be found in the `dist/` folder.

## CI/CD Pipeline

This project is configured with **GitHub Actions** to automatically build the application whenever code is pushed to the `main` or `master` branch.

### Workflow Details
- **File**: `.github/workflows/build.yml`
- **Trigger**: Pushes to `main`, `master`, and Pull Requests.
- **Environment**: Builds on `windows-latest` (Changeable in the workflow file if Mac/Linux builds are preferred).
- **Artifacts**: The built executable is uploaded as a build artifact, which you can download from the "Actions" tab in GitHub.
