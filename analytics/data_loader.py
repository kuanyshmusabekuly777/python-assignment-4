import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = [row for row in reader]
            print(f"Successfully loaded {len(self.students)} students.")
        except Exception as e:
            print(f"Error loading CSV: {e}")

    def preview(self):
        if self.students:
            print("Data Preview:", self.students[:5])