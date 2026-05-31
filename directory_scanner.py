import os

class MissingFileOrFolderError(Exception):
    pass


def scan_directory():

    path = input("Enter path: ")

    try:
        if not os.path.exists(path):
            raise FileNotFoundError("Invalid path!")

        for root, dirs, files in os.walk(path):
            print(root)

            for f in files:
                print(f)

    except Exception as e:
        print(e)