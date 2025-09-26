# Simple MOV to MP4 Batch Converter 🎬

A user-friendly Python script that automates the process of converting all `.mov` video files in a folder to `.mp4`. It uses a graphical interface to select folders, making it easy for anyone to use.



## ## Features ✨

* **Batch Conversion**: Convert an entire folder of `.mov` files in one go.
* **Simple GUI**: Uses pop-up windows to select your source and destination folders—no need to edit the code.
* **Fast & High-Quality**: Uses FFmpeg's `copy` codec for the video stream, which is incredibly fast and preserves the original video quality.
* **Cross-Platform**: Works on Windows, macOS, and Linux.

***

## ## Requirements 🛠️

Before you can run this script, you need two things installed on your computer.

### 1. Python

This script is written in Python. You can download it from the [official Python website](https://www.python.org/downloads/). `tkinter`, the library used for the pop-up windows, is included with most Python installations.

### 2. FFmpeg

This script **requires FFmpeg** to handle the video conversion. You must install it and add it to your system's PATH.

* **Windows**: Download a build from [Gyan.dev](https://www.gyan.dev/ffmpeg/builds/) or [BtbN](https://github.com/BtbN/FFmpeg-Builds/releases) and add it to your PATH.
* **macOS**: The easiest way is using Homebrew: `brew install ffmpeg`
* **Linux**: Use your package manager: `sudo apt update && sudo apt install ffmpeg`

To check if it's installed correctly, open a **new** terminal and type `ffmpeg -version`. If you see version details, you're all set!

***

## ## How to Use 🚀

1.  **Get the Script**
    * Clone this repository:
        ```bash
        git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git)
        ```
    * Or, just download the `convert_videos.py` file.

2.  **Run the Script**
    * Navigate to the script's directory in your terminal.
    * Run the following command:
        ```bash
        python convert_videos.py
        ```

3.  **Select Your Folders**
    * A window will pop up asking you to **select the source folder** containing your `.mov` files.
    * A second window will pop up asking you to **select the destination folder** where the new `.mp4` files will be saved.

4.  **Done!**
    * The script will begin processing the files. You can watch the progress in the terminal. Once finished, you'll find all your converted videos in the destination folder you chose.

***
