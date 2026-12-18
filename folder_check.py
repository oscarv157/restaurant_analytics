from pathlib import Path
import shutil
import os

source_dir = Path("/Volumes/ESD-USB/Restaurant Sales Data") #this should be the usb path
file_inc = Path("data_files/incoming")
file_dest = Path("data_files/approved")
file_dup = Path("data_files/duplicated")
file_rej = Path("data_files/rejected")

# file_dir = Path("data_files/test4cleanup") #this should be called test_dir

def usb_move():
    file_inc.mkdir(parents= True, exist_ok= True) #making sure file_dir exists

    if not source_dir:
        print("USB Source not found. Please insert USB.")
        return
    else:
        print("Moving folders from USB to incoming folder")
        if any(source_dir.iterdir()):
            for items in source_dir.iterdir():
                shutil.move(items, file_inc / items.name)



def file_check():
    if file_inc.is_dir():
        if any(file_inc.iterdir()):
            print("Files in incoming folder:")
            for item in file_inc.iterdir():
                print(item.name)
                if item.suffix.lower() == '.xls' or item.suffix.lower() == '.xlsx': #change .txt to .xls
                    # file_jump(item)
                    shutil.move(item, file_dest / item.name)
                    print(f"File has been moved to approved")
                else:
                    print(f"File has been moved to rejected")
                    shutil.move(item, file_rej / item.name)

    #else:
    if not any(file_inc.iterdir()):
        print("No files in incoming folder")

#file_check()


def file_jump(): #testing purposes
    """ using shutil since it can move files directly from the usb to project folders"""
    for files in os.listdir(file_inc):
        source_path = os.path.join(file_inc, files) #change file_dir to source_dir which is the usb path
        dest_path = os.path.join(file_dest, files)

        #to-do: add validation for file. can be sent to approved, duplicated, or rejected

        if os.path.isfile(source_path):
            shutil.move(source_path, dest_path)
            print("file has been moved")

def file_reverse(): #this is just for testing purposes
    for folder in (file_dest, file_rej):
        for name in os.listdir(folder):
            source_path = os.path.join(folder, name)
            dest_path = os.path.join(file_inc, name)

            if os.path.exists(dest_path):
                continue

            shutil.move(source_path, dest_path)
            print(f"{name} have been moved back")

#file_reverse()

def base_cleanup(): #maybe also pass a variable here for specific path
    file_dir = Path("data_files/test4cleanup")
    for item in file_dir.iterdir(): #this removes files from base source to avoid future duplicates
        item.unlink()


def run():
    usb_move()
    file_check()

if __name__ == "__main__":
    run() #might replace with run()