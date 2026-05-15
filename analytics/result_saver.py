import json

class ResultSaver:
    def __init__(self, data, filepath):
        self.data = data
        self.filepath = filepath

    def save_json(self):
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=4)
            print(f"Result saved to {self.filepath}")
        except Exception as e:
            print(f"Error saving JSON: {e}")