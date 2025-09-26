import os
import subprocess
import tkinter as tk
from tkinter import filedialog

def convert_mov_to_mp4():

    # Hide the main tkinter window
    root = tk.Tk()
    root.withdraw()

    # --- Get Source Folder ---
    print("Please select the folder containing your .mov files.")
    source_folder = filedialog.askdirectory(title="Select Source Folder with .mov files")

    if not source_folder:
        print("No source folder selected. Exiting.")
        return

    # --- Get Destination Folder ---
    print("Please select the folder where you want to save the converted .mp4 files.")
    destination_folder = filedialog.askdirectory(title="Select Destination Folder for .mp4 files")

    if not destination_folder:
        print("No destination folder selected. Exiting.")
        return

    print(f"\nSource folder: {source_folder}")
    print(f"Destination folder: {destination_folder}\n")

    # --- Find and Convert Videos ---
    files_converted = 0
    for filename in os.listdir(source_folder):
        # Check if the file is a .mov file (case-insensitive)
        if filename.lower().endswith(".mov"):
            # Construct full file paths
            input_path = os.path.join(source_folder, filename)
            
            # Create the new filename with .mp4 extension
            output_filename = os.path.splitext(filename)[0] + ".mp4"
            output_path = os.path.join(destination_folder, output_filename)

            print(f"🎬 Converting '{filename}'...")

            # The FFmpeg command to execute
            # -i: specifies the input file
            # -c:v copy: copies the video stream without re-encoding (very fast)
            # -c:a aac: encodes the audio to AAC, a standard for mp4
            command = [
                'ffmpeg',
                '-i', input_path,
                '-c:v', 'copy',
                '-c:a', 'aac',
                output_path
            ]
            
            try:
                # Execute the command
                subprocess.run(command, check=True, capture_output=True, text=True)
                print(f"✅ Successfully converted to '{output_filename}'")
                files_converted += 1
            except subprocess.CalledProcessError as e:
                # If FFmpeg fails, print the error
                print(f"❌ ERROR converting '{filename}':")
                print(e.stderr)
            print("-" * 20) # Separator for clarity

    if files_converted > 0:
        print(f"\nAll done! Converted {files_converted} video(s).")
    else:
        print("\nNo .mov files were found in the selected source folder.")


# Run the main function
if __name__ == "__main__":
    convert_mov_to_mp4()