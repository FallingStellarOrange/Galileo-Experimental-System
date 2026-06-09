# Galileo Experimental System Project Documentation

Project Start Date: **2026-05-30**
Last Document Edit: **2026-06-09**
Language: **English**

---

## Table of Contents

- [Project Overview](#project-overview)
- [Version Information](#version-information)
    - [Programming Language](#programming-language)
    - [Libraries](#libraries)
- [File Descriptions](#file-descriptions)
    - [Root Directory](#root-directory)
    - [./docs Directory](#docs-directory)
        - [./docs/project_docs Directory](#docsproject_docs-directory)
    - [./assets Directory](#assets-directory)
        - [./assets/img Directory](#assetsimg-directory)
        - [./assets/img/ico Directory](#assetsimgico-directory)
        - [./assets/img/bg Directory](#assetsimgbg-directory)
    - [./src Directory](#src-directory)
        - [./src/gui Directory](#srcgui-directory)
- [Code Description](#code-description)
    - [./src/gui - Graphical User Interface Library](#srcgui---graphical-user-interface-library)
        - [\_\_init__.py](#__init__py)
        - [home.py](#homepy)
        - [tool.py](#toolpy)
- [Update Log](#update-log)
    - [feature/20260530/01](#feature2026053001)
    - [feature/20260530/02](#feature2026053002)
    - [feature/20260530/03](#feature2026053003)
    - [feature/20260609/01](#feature2026060901)
- [Bug Fixes](#bug-fixes)

---

## Project Overview

**Galileo Experimental System**, Chinese name **伽利略实验系统**, abbreviated as **GES**, is independently developed in Python by _Falling·Stellar Orange_.

This system aims to build a **data processing and management system** to assist actual experiments. By processing and managing data in real time, it improves experimental efficiency, fosters innovation, reduces tedious calculation processes, and provides immediate **data processing, visualization, and scientific data organization** for experiments.

The project will include the following functions:
- **Experiment Project Management**: The system can store data including experiment name, experimental equipment, operators, experiment time, steps, data, conclusions, etc., to manage each experimental project.
- **Data Processing**: The system has built-in mathematical operations and can perform real-time calculations such as average calculation, theoretical value computation, and scientific calculations as needed, providing quick data results.
- **Visualization Processing**: The system can visualize corresponding data into various charts or functions as needed, enabling more intuitive comparison of data and deriving experimental conclusions.
- **Multimedia Storage**: The system provides multimedia storage functions, such as images, videos, and audio, to ensure records of intuitive experimental videos, audio, or operation demonstrations.

---

## Version Information
### Programming Language
- **Python**
    1. **Bit**: 32-bit
    2. **Version**: 3.13.2
### Libraries
- **maliang**
    1. **Version**: 3.1.3
- **PIL (Pillow)**
    1. **Version**: 11.1.0

---

## File Descriptions
### Root Directory
**Description**: Project root directory
1. [.gitignore](.gitignore)
    - **Created**: 2026-05-30
    - **Modified**: 2026-05-30
    - **File Type**: Git Ignore source file
    - **Description**: Declares files to be excluded from GitHub uploads, such as code configuration files, workspace files, etc.
2. [LICENSE](LICENSE)
    - **Created**: 2026-05-30
    - **Modified**: 2026-05-30
    - **File Type**: File
    - **Description**: License declaration file, currently using the _MIT License_
3. [README.md](README.md)
    - **Created**: 2026-05-30
    - **Modified**: 2026-05-30
    - **File Type**: Markdown source file
    - **Description**: Project basic information introduction file

### ./docs Directory
**Description**: Unified storage directory for project-related documentation

### ./docs/project_docs Directory
**Description**: Storage directory for project documentation in other languages
1. [docs/project_docs/project_docs_en.md](docs/project_docs/project_docs_en.md)
    - **Created**: 2026-05-30
    - **Modified**: 2026-06-09
    - **File Type**: Markdown source file
    - **Description**: English version of project documentation

### ./assets Directory
**Description**: Project assets directory

### ./assets/img Directory
**Description**: Image assets directory

### ./assets/img/ico Directory
**Description**: Icon assets directory
1. [assets/img/ico/galileo_400x400.png](assets/img/ico/galileo_400x400.png)
    - **Created**: 2026-05-30
    - **Modified**: 2026-05-30
    - **File Type**: PNG image file
    - **Description**: Software icon in PNG format, dimensions 400px width × 400px height, resolution 400x400
2. [assets/img/ico/galileo_128x128.ico](assets/img/ico/galileo_128x128.ico)
    - **Created**: 2026-05-30
    - **Modified**: 2026-05-30
    - **File Type**: ICO icon file
    - **Description**: Software icon in ICO format, dimensions 128px width × 128px height, resolution 128x128

### ./assets/img/bg Directory
**Description**: Background assets directory
1. [assets/img/bg/background_default.png](assets/img/bg/background_default.png)
    - **Created**: 2026-06-09
    - **Modified**: 2026-06-09
    - **File Type**: PNG image file
    - **Description**: Software home page PNG background, dimensions 3840px width × 2160px height, resolution 3840x2160 (4K)

### ./src Directory
**Description**: Source code directory

### ./src/gui Directory
**Description**: Graphical user interface source code directory
1. [./src/gui/\_\_init__.py](src/gui/__init__.py)
    - **Created**: 2026-05-30
    - **Modified**: 2026-05-30
    - **File Type**: Python source file
    - **Description**: GUI library declaration file
2. [./src/gui/home.py](src/gui/home.py)
    - **Created**: 2026-05-30
    - **Modified**: 2026-06-09
    - **File Type**: Python source file
    - **Description**: Home page source code in the GUI library
3. [./src/gui/tool.py](src/gui/tool.py)
    - **Created**: 2026-05-30
    - **Modified**: 2026-06-09
    - **File Type**: Python source file
    - **Description**: Tool provider source code in the GUI library

---

## Code Description
### ./src/gui - Graphical User Interface Library
**Created**: 2026-05-30
#### \_\_init__.py
1. **Created**: 2026-05-30
2. **Modified**: 2026-05-30
3. **File Location**: [./src/gui/\_\_init__.py](src/gui/__init__.py)
4. **Overview**: Provides declaration for the graphical user interface
5. **Code Logic**:
    - Defines basic library information: version `__version__`, author `__author__`, creation time `__created__`
6. **Imports**: None
7. **Global Variables**:
    - **\_\_version__** (_str_): GUI library version number
    - **\_\_author__** (_str_): GUI library author
    - **\_\_created__** (_str_): GUI library creation time
8. **Functions**: None
9. **Classes**: None


#### home\.py
1. **Created**: 2026-05-30
2. **Modified**: 2026-06-09
3. **File Location**: [./src/gui/home.py](src/gui/home.py)
4. **Overview**: Home page source code for the graphical user interface library
5. **Code Logic**:
    - Imports relevant libraries
    - Defines the `Home` class to instantiate the home root window
    - Checks if run directly (not imported); if true, instantiates the window
6. **Imports**:
    - **tool -> SpecialStructure** (_class_): Provides icon and background structure instantiation
    - **maliang -> Tk** (_class_): Main window class
    - **maliang -> Canvas** (_class_): Canvas drawing class
    - **PIL.ImageTk -> PhotoImage** (_class_): Provides type validation for icon instances
7. **Global Variables**: None
8. **Functions**: None
9. **Classes**:
    - **Home**:
        1. **Overview**: Base class for the home page
        2. **Variables**:
            - **self.root** (_Tk_): Main window instance
            - **self.bg_photo** (_PhotoImage_): Image loading cache
            > Prevents Python garbage collection from causing display loss
            - **self.canvas_bg** (_Canvas_): Background drawing canvas
        3. **Methods**:
            - **\_\_init__**:
                1. **Overview**: Constructor of the `Home` class
                2. **Parameters**:
                    - **size** (_tuple[int, int]_): Window size, default `[1280, 720]`
                    - **title** (_str_): Window title, default `"伽利略实验系统 Galileo Experimental System"`
                    - **icon** (_PhotoImage_ | _None_): Window icon, default `None`
                3. **Variables**:
                    - **icon** (_PhotoImage_): Icon instance
                4. **Code Logic**:
                    - Instantiates the root window `self.root` with the obtained size parameter `size` and title parameter `title`
                    - Checks if the icon parameter `icon` is `None`; if so, assigns `SpecialStructure.icon_processing()` to load the default icon instance
                    - Sets the window icon via `self.root.iconphoto` to `icon`
                    - Disables window resizing in both horizontal and vertical directions via `self.root.resizable(False, False)`
                    - Creates a canvas `self.canvas_bg` for background drawing, providing parent window and size parameters
                    - Packs `self.canvas_bg` into the window with stretch (vertical and horizontal) and fill (full window) settings
                    - Loads the background image as a drawable `PhotoImage` instance into `self.bg_photo`
                    - If `self.bg_photo` is not empty, draws it as the image background; otherwise, uses a solid color background as a fallback
                5. **Returns**: `None`
            - **run**:
                1. **Overview**: Main window launch function
                2. **Parameters**: None
                3. **Variables**: None
                4. **Code Logic**:
                    - Calls `self.root.mainloop` to enter the window event loop, i.e., display the window
                5. **Returns**: `None`
        
#### tool\.py
1. **Created**: 2026-05-30
2. **Modified**: 2026-06-09
3. **File Location**: [./src/gui/tool.py](src/gui/tool.py)
4. **Overview**: Provides various non-graphical utility functions for the GUI library
5. **Code Logic**:
    - Imports relevant libraries
    - Defines the `PathHandling` class, providing path handling utilities
    - Defines the `SpecialStructure` class, providing special structure processing utilities
6. **Imports**:
    - **os -> path as op** (_module_): Provides path handling support
    - **PIL -> Image, ImageTk** (_classes_): Provides necessary classes for converting image files to `PhotoImage`
7. **Global Variables**: None
8. **Functions**: None
9. **Classes**:
    - **PathHandling**:
        1. **Overview**: Class containing various path handling functions
        2. **Variables**: None
        3. **Methods**:
            - _@staticmethod_ **base_dir_search**
                > Note: This method must only be called from files located under ./src/gui; calling from other locations will return an incorrect path.
                1. **Overview**: Provides the absolute root directory path for code under ./src/gui
                2. **Parameters**: None
                3. **Variables**:
                    - **base_dir** (_str_): Stores the returned absolute root directory path
                4. **Code Logic**:
                    - First retrieves the absolute path of the current file via `op.abspath(__file__)`
                    - Applies `op.dirname` three consecutive times to traverse up to the project root directory, storing the result in `base_dir`
                    - Returns `base_dir`
                5. **Returns**: `base_dir` (_str_)
    - **SpecialStructure**:
        1. **Overview**: Class containing functions for special processing of various structures
        2. **Variables**: None
        3. **Methods**:
            - _@staticmethod_ **icon_processing**
                1. **Overview**: Converts an icon image file into a `PhotoImage` instance usable by the maliang framework
                2. **Parameters**:
                    - **path** (_str_): Path of the image file to be instantiated
                3. **Variables**:
                    - **path** (_str_): Path of the image file to be instantiated
                    - **image** (_Image_): Stores the `Image` instance created by opening the image with PIL
                4. **Code Logic**:
                    - First checks if the incoming `path` is `None`; if so, sets it to the default `r"assets/img/ico/galileo_400x400.png"`, the software icon path
                    - Checks if the path is relative (relative to the root directory); if so, joins it with the absolute root directory path obtained via `PathHandling.base_dir_search()` to form the absolute path
                    - Opens the image file via `Image.open()` and stores it as an `Image` instance in `image`
                5. **Returns**: `ImageTk.PhotoImage(image)` (_ImageTk.PhotoImage_)
            - _@staticmethod_ **background_processing**
                1. **Overview**: Converts a background image file into a `PhotoImage` instance usable by the maliang framework
                2. **Parameters**:
                    - **path** (_str_): Path of the image file to be instantiated
                    - **size** (_tuple[int, int]_): Background size
                3. **Variables**:
                    - **path** (_str_): Path of the image file to be instantiated
                    - **image** (_Image_): Stores the `Image` instance created by opening the image with PIL
                4. **Code Logic**:
                    - First checks if the incoming `path` is `None`; if so, sets it to the default `r"assets/img/bg/background_default.png"`, the default background path
                    - Checks if the path is relative (relative to the root directory); if so, joins it with the absolute root directory path obtained via `PathHandling.base_dir_search()` to form the absolute path
                    - Attempts to:
                        - Open the image file via `Image.open()` and store it as an `Image` instance in `image`
                        - If a size is provided, resize the background image to the specified dimensions
                    If a `FileNotFoundError` or `OSError` (file corruption) occurs, returns `None` to avoid crashing
                5. **Returns**: `ImageTk.PhotoImage(image)` (_ImageTk.PhotoImage_) or `None`
        

---

## Update Log
### **feature/20260530/01**
- **Start Date**: 2026-05-30
- **Completion Date**: 2026-05-30
- **Updates**:
    1. Improved project documentation system, see [Project Documentation](project_docs_zh.md)
    2. Synchronized updates to English version, see [Project Documentation (English)](docs/project_docs/project_docs_en.md)
    3. Unified all Markdown file date formats to `YYYY-MM-DD`
    4. Added project documentation hyperlinks in descriptions, see [Introduction File](README.md)

### **feature/20260530/02**
- **Start Date**: 2026-05-30
- **Completion Date**: 2026-05-30
- **Updates**:
    1. Added software icons in PNG and ICO formats, see [PNG Icon](assets/img/ico/galileo_400x400.png) and [ICO Icon](assets/img/ico/galileo_128x128.ico)
    2. Synchronized icon information to project documentation, see [Project Documentation](project_docs_zh.md) and [Project Documentation (English)](docs/project_docs/project_docs_en.md)

### **feature/20260530/03**
- **Start Date**: 2026-05-30
- **Completion Date**: 2026-05-30
- **Updates**:
    1. Added `__pycache__/` type folders to `.gitignore` to prevent local Python compiled files from being uploaded to the remote repository, see [Git Ignore source file](.gitignore)
    2. Added "Version Information" section to project documentation to clarify versions used during development and prevent version conflicts, see [Project Documentation](project_docs_zh.md) and [Project Documentation (English)](docs/project_docs/project_docs_en.md)
    3. Added ./src source code directory and ./src/gui graphical user interface library directory
    4. Created the declaration file \_\_init__.py for the ./src/gui graphical user interface library, see [\_\_init__.py](src/gui/__init__.py)
    5. Created the home page code file home.py, implementing initial window creation, see [home.py](src/gui/home.py)
    6. Created the utility provider file tool.py for the GUI library, implementing absolute path resolution and image-to-PhotoImage instantiation, see [tool.py](src/gui/tool.py)

### **feature/20260609/01**
- **Start Date**: 2026-06-09
- **Completion Date**: 2026-06-09
- **Updates**:
    1. Modified home.py to disable window resizing, see [home.py](src/gui/home.py)
    2. Modified home.py to add background support for the home page, see [home.py](src/gui/home.py)
    3. Modified tool.py to implement background image to PhotoImage instantiation, see [tool.py](src/gui/tool.py)
    4. Added default background image, see [background_default.png](assets/img/bg/background_default.png)
    5. Corrected wording issues in previous documentation

---

## Bug Fixes