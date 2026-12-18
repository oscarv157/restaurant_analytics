import folder_check
import data_parse
import data_clean

def main():

    #Folder check step:
    print("Moving files to proper directory")
    folder_check.run()

    #Data Parsing Step:
    print("Running data parsing")
    data_parse.run()

    #Data Cleaning
    print("Cleaning Data")
    data_clean.run()

if __name__ == "__main__":
    main()