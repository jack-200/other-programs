# Other-Programs

A collection of standalone programs offering tools for file management, system optimization, and programming utilities.

## 📋 Table of Contents

- [📄 PDF and Image Tools](#-pdf-and-image-tools)
- [🌐 Web Content Downloader](#-web-content-downloader)
- [🪟 Window Manager](#-window-manager)
- [📁 Directory Filter](#-directory-filter)
- [📊 Report Generator](#-report-generator)
- [🚀 Setup Instructions](#-setup-instructions)

---

## 📄 [PDF and Image Tools](pdf-and-image-tools/main.pyw)

![PDF and Image Tools Interface](https://github.com/user-attachments/assets/2e4c670b-68d0-4e74-9124-260b949225cb)

A comprehensive GUI application for PDF and image manipulation with various processing capabilities.

### 📋 PDF Operations

| Feature              | Description                                                                                                                                             |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Merge PDFs**       | Combines all PDFs in the directory into one PDF file                                                                                                    |
| **Stitch PDFs**      | Stitches all PDF pages into one, creating vertical and horizontal versions                                                                              |
| **Encrypt PDF**      | Encrypts PDFs in the directory with a user-provided key                                                                                                 |
| **Save Page Range**  | Saves a range of pages from each PDF file. Formats: `9-99` for pages 9 to 99, `-99` for pages 1 to 99, `99-` for page 99 onwards, `99` for page 99 only |
| **Enhance Contrast** | Enhances the contrast of a PDF by 25%                                                                                                                   |
| **PDF To Image**     | Converts PDF pages to individual PNG files                                                                                                              |

### 🖼️ Image Operations

| Feature                | Description                                                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| **Image To PDF**       | Converts PNG and JPG files to individual PDFs                                                                                     |
| **Crop Images**        | Crops images based on predefined dimensions                                                                                       |
| **Merge Images**       | Merges all image files in the directory and saves them as a combination of horizontally and vertically merged PNG and JPG formats |
| **Convert PNG ↔️ JPG** | Converts existing image files between PNG and JPG formats                                                                         |
| **Img To ICO**         | Converts image files to ICO format                                                                                                |
| **Get Image Colors**   | Gets the average color and most common colors of all images in the directory                                                      |
| **Crop By 90%**        | Crops images by 90% of their dimensions, removing the outer parts of the image                                                    |
| **SVG WEBP to PNG**    | Converts SVG and WEBP files to PNG format                                                                                         |
| **Crop Solid Edges**   | Automatically crops solid color border margins from images                                                                        |
| **Split Tall Images**  | Slices large/tall images into overlapping pieces of a specific size (default 1080px) to prevent LLM Web UI compression            |

### 🛠️ General File Operations

| Feature                | Description                                                                          |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Resave Files**       | Performs lossless optimization and strips metadata from PDFs and images              |
| **Sanitize**           | Strips metadata and sets a generic filename (`document.pdf` or `image.ext`)          |
| **Print Info**         | Prints out the metadata for all image and PDF files                                  |
| **Rename Files**       | Renames all files in a directory with a specified base name and sequential numbering |
| **Duplicate Detector** | Scans a directory and identifies any duplicate files using MD5 hashing               |

### ⚙️ Settings

| Feature             | Description                                                           |
| ------------------- | --------------------------------------------------------------------- |
| **Restart Program** | Restarts the program to apply code changes and detach from file usage |
| **Quit**            | Handles quit button click event                                       |

### 🔧 Configuration

- Files are processed in alphabetical order
- The variable `PATH_TO_FOLDER` points to the source directory. It defaults to the `Downloads/PDF-IMG` folder
- **Poppler is required** for the **PDF to Image** and **Enhance Contrast** features. Install it as follows:
  - **Windows**: Download the latest binary from [github.com/oschwartz10612/poppler-windows](https://github.com/oschwartz10612/poppler-windows/releases/), extract it, and add the `bin` folder to your System PATH environment variable.
  - **macOS**: `brew install poppler`
- `cairosvg` and `img2pdf` require additional dependencies. They enable the conversion of SVG files to PNG and increase the contrast of PDFs

---

## 🌐 [Web Content Downloader](web-content-downloader/main.py)

![Web Content Downloader Interface](https://github.com/jack-200/other-programs/assets/86848773/f61602b8-f7b5-4e7f-a7c1-36cd3c115d47)
![Web Content Downloader Example](https://github.com/jack-200/Other-Programs/assets/86848773/3933d1f2-21cb-4f3e-92cc-15de7be5c46b)

Simple standalone tool to download YouTube videos as MP4 and webpages as PDF.

### 📋 Features

| Feature                    | Description                                                                              |
| -------------------------- | ---------------------------------------------------------------------------------------- |
| **YouTube Video Download** | Downloads YouTube videos as MP4 files                                                    |
| **Webpage to PDF**         | Converts webpages to PDF format                                                          |
| **Playlist Support**       | Inputting a YouTube playlist will copy all video links in that playlist to the clipboard |
| **Local Storage**          | Files are saved in same location as script                                               |

### 🔧 Requirements

- **wkhtmltopdf** is needed for webpage conversion and can be downloaded from https://wkhtmltopdf.org/

---

## 🪟 [Window Manager](window-manager/main.pyw)

![Window Manager Interface](https://github.com/jack-200/other-programs/assets/86848773/fdedc72a-0016-46e0-8cb8-ab6aac16fd14)

A tool for managing windows on the desktop with comprehensive window control functionalities.

### 📋 Features

| Feature                  | Description                                                    |
| ------------------------ | -------------------------------------------------------------- |
| **Print**                | Outputs details (title, position, size) of all visible windows |
| **Update**               | Modifies the specified window's location and dimensions        |
| **Toggle**               | Applies Update and additionally toggles window visibility      |
| **Settings Persistence** | Input values are saved to a .json file                         |

### 🔧 Installation as Executable

This program can be converted to an executable using PyInstaller:

```bash
cd window-manager
pyinstaller --onefile --windowed main.pyw
```

---

## 📁 [Directory Filter](directory-filter/main.pyw)

![Directory Filter Interface](https://github.com/jack-200/other-programs/assets/86848773/4d4429af-28c5-4db4-a068-150aab34edf2)

A tool for filtering files in a directory with multiple filtering options and file management capabilities.

### 📋 Features

| Feature                 | Description                                                                              |
| ----------------------- | ---------------------------------------------------------------------------------------- |
| **Filter by File Type** | Files in the source directory that match the specified list of file types                |
| **Filter by Substring** | Files in the source directory whose names contain the specified substring                |
| **Filter by Regex**     | Files in the source directory whose names match the specified regular expression pattern |
| **Copy Files**          | The filtered files can be copied to a specified destination directory                    |

---

## 📊 [Report Generator](report-generator/main.ps1)

![Report Generator Output](https://github.com/jack-200/other-programs/assets/86848773/43e68edb-0c8f-4773-a053-147f9e04e3c2)

This PowerShell script generates comprehensive system reports and saves them in the user's Downloads folder with the current date in the filename.

### 📋 Generated Reports

| Report Type            | Description                                         |
| ---------------------- | --------------------------------------------------- |
| **Battery Report**     | Current battery status and detailed battery history |
| **System Information** | Comprehensive system information report             |
| **DirectX Diagnostic** | Graphics and multimedia diagnostics report          |

### 🔧 Setup Requirements

| Requirement                   | Command/Description                                                       |
| ----------------------------- | ------------------------------------------------------------------------- |
| **Enable PowerShell Scripts** | Use `Set-ExecutionPolicy RemoteSigned`. Note the potential security risks |
| **Run with Admin Rights**     | Use `powershell.exe -File "C:\path\to\script.ps1"`                        |

---

## 🚀 Setup Instructions

### 💾 Installation

1. **Install uv**:
   - **macOS/Linux**: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - **Windows**: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

2. **Clone the repository**:
   ```bash
   git clone https://github.com/jack-200/other-programs.git
   cd other-programs
   ```

### ▶️ Running the Applications

There is no manual setup or environment configuration required. Simply use `uv run` to automatically create the environment, install dependencies, and run any script.

#### Command Line Usage

```bash
# PDF and Image Tools
uv run pdf-and-image-tools/main.pyw

# Web Content Downloader
uv run web-content-downloader/main.py

# Directory Filter
uv run directory-filter/main.pyw

# Window Manager
uv run window-manager/main.pyw
```

#### GUI Shortcuts

On macOS, double-click the `.command` files in `shortcuts/`.
On Windows, double-click the `.vbs` files in `shortcuts/`.
