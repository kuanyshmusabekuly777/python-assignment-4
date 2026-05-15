class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"

class TopStudentsAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        sorted_students = sorted(self.students, key=lambda x: float(x.get('GPA', 0)), reverse=True)
        self.result = {
            "total_students": len(self.students),
            "top_10": sorted_students[:10] # Required key for Variant D
        }

    def print_results(self):
        # Task 3: Overriding with header/foot
        print("TOP STUDENTS ANALYSIS REPORT")
        super().print_results()

    def __str__(self):
        return f"TopStudentsAnalyser: Elite Student Metrics, {len(self.students)} students"