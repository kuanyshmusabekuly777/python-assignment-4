import os

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print(f"File {self.filename} found.")
        else:
            print(f"Warning: File {self.filename} NOT found.")

    def create_output_folder(self):
        if not os.path.exists('output'):
            os.makedirs('output')
            print("Folder 'output' created successfully.")