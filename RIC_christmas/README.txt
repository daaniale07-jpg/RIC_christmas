============================================================
  RIC_christmas — Robot, Tree Arm & Christmas Gift
============================================================

Organization:
  Robotic Innovation Center - Iran University of Science and Technology (IUST)
  (مرکز نوآوری های دانشگاه علم و صنعت ایران)

Author / Creator:
  Danial Arabi Ardehali

------------------------------------------------------------
Project Description
------------------------------------------------------------
A 14-second coloured ASCII animation built with Python, NumPy,
Pillow, and Pygame with a resizable window (aspect-ratio-preserving
letterbox scaling), base-frame caching, and MP4 export.

------------------------------------------------------------
Project Structure
------------------------------------------------------------
  RIC_christmas/
  ├── RIC_christmas.py         # Main animation script (resizable window)
  ├── requirements.txt         # Python dependencies
  ├── README.txt               # Project documentation & attribution
  └── build_windows_exe.bat    # Windows helper script to build RIC_christmas.exe

------------------------------------------------------------
Important Note About .exe Build
------------------------------------------------------------
This archive was generated in a Linux sandbox environment where
PyInstaller cannot cross-compile a real Windows PE (.exe) binary.
To generate RIC_christmas.exe natively:
  1. Extract RIC_christmas/ on Windows.
  2. Double-click build_windows_exe.bat (or run it in PowerShell/CMD).
  3. Find the compiled executable at dist\RIC_christmas.exe.

------------------------------------------------------------
Usage (Python)
------------------------------------------------------------
  python RIC_christmas.py
  python RIC_christmas.py --export out.mp4

Controls:
  Space   Pause / Resume
  R       Restart animation
  S       Save screenshot (PNG, full resolution)
  Esc     Quit
