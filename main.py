import os
import shutil
import tkinter as tk
from tkinter import filedialog

def organize_folder(folder_path):
    categories = {
        "Images"    :[".jpg",".jpeg",".png",".gif",".webp"],
        "Videos"    :[".mp4",".mov",".avi",".mkv"],
        "Documents" :[".pdf",".docx",".txt",".xlsx",".pptx"],
        "Audio"     :[".mp3",".wav",".flac"],
        "Code"      :[".py",".js",".html",".css"],
        "Archives"  :[".zip",".rar",".7z"],
        "Installers":[".exe",".msi",".dmg",".pkg",".msix"]
    }
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()

            for category, extentions in categories.items():
                if ext in extentions:
                    dest_folder = os.path.join(folder_path, category)
                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(file_path,os.path.join(dest_folder, filename))
                    print(f"Moved {filename} to {category}")
def browse_folder():
    folder = filedialog.askdirectory(title="Select a folder to ordganize.")
    if folder:
        folder_entry.delete(0,tk.END)
        folder_entry.insert(0,folder)
def run_organizer():
    folder = folder_entry.get()
    if folder:
        organize_folder(folder)
        status_lable.config(text="Done! Your files have been organized")
    else:
        status_lable.config(text="Please select file path.")
if  __name__ == "__main__":
    #folder = input("Please enter the folder path you want to organize.")
    #organize_folder(folder)
    app = tk.Tk()
    app.title("Folder Organizer")
    app.geometry("500x200")
    app.resizable(False,False)

    folder_entry = tk.Entry(app,width=50)
    folder_entry.pack(pady=20)

    browser_btn = tk.Button(app,text="Browse",command=browse_folder)
    browser_btn.pack()
    
    organize_button = tk.Button(app,text="Organize",command=run_organizer)
    organize_button.pack(pady=10)

    status_lable = tk.Label(app,text="")
    status_lable.pack()

    app.mainloop() 
