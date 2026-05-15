from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import TopStudentsAnalyser, DataAnalyser


def main():
    fm = FileManager('students.csv')
    fm.check_file()
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()

    if dl.students:
        analysers = [
            TopStudentsAnalyser(dl.students),
            DataAnalyser(dl.students)
        ]

        print("\nПолиморфизм")
        for a in analysers:
            print(f"Работает: {a}")
            a.analyse()
            a.print_results()

        saver = ResultSaver(analysers[0].result, 'output/result.json')
        report = Report(analysers[0], saver)
        report.generate()

        print("\nПрограмма успешно завершена.")


if __name__ == "__main__":
    main()