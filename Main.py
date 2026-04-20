import os
import csv
import json

#file_manager
class FileManager():
    def __init__(self, filename):
        self.filename = filename
    
    def check_filename(self):
        print("checking file ...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}\n")
            return True
        else:
            print(f"Error: File '{self.filename}' not found.\n")
            return False
    
    def create_output_folder(self, folder='output_1'):
        print("Checking output folder ...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Folder '{folder}' created successfully.\n")
        else:
            print(f"Folder '{folder}' already exists.\n")


#data_loader
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []
    
    def load(self):
        print("loading data ...")
        try:
            with open(self.filename, encoding = "utf-8") as f:
                self.students = list(csv.DictReader(f))
                print(f"Loaded {len(self.students)} students.\n")
                return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.\n")
            return self.students
    
    def preview(self, n=5):
        print(f"Previewing first {n} students:\n")
        print("=" * 30)
        for i in range(n):
            s = self.students[i]
            print(s["student_id"], s["age"], s["gender"], s["country"], f"GPA: {s['GPA']}", sep=" | ")
        print("=" * 30)


#data_analyser - Diyar marker
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}
    
    def analyze(self):
        print("Analyzing data ...")
        gpas = []
        high_performers = 0

        for student in self.students:
            try:
                gpa_val = float(student['GPA'])
            except ValueError:
                print(f"Warning: could not convert value for student {student['student_id']} - skipping row.")
                continue
            
            gpas.append(gpa_val)
        
            if gpa_val > 3.5:
                high_performers += 1

        min_gpa = min(gpas)
        max_gpa = max(gpas)
        avg_gpa = sum(gpas) / len(gpas)

        high_gpa = list(filter(lambda s: float(s['GPA']) > 3.8, self.students))
        gpa_values = list(map(lambda s: float(s['GPA']), self.students))
        hard_workers = list(filter(lambda s: float(s['study_hours_per_day']) > 4, self.students))

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(self.students),
            "min_gpa": min_gpa,
            "max_gpa": max_gpa,
            "avg_gpa": avg_gpa,
            "high_performers": high_performers,
            "high_gpa": high_gpa,
            "gpa_values": gpa_values,
            "hard_workers": hard_workers
        }

        print("Analysis complete.\n")
        return self.result

    def print_result(self):
        print("=" * 30)
        print(f"Analysis: {self.result['analysis']}")
        print("=" * 30)
        print(f"Total students: {self.result['total_students']}")
        print(f"Minimum GPA: {self.result['min_gpa']}")
        print(f"Maximum GPA: {self.result['max_gpa']}")
        print(f"Average GPA: {self.result['avg_gpa']}")
        print("secret Diyar marker")
        print(f"High performers: {self.result['high_performers']}")
        print("=" * 30)

        print("-" * 30)
        print("Lambda / Map / Filter")
        print("-" * 30)
        print(f"Students with GPA > 3.8 : {len(self.result['high_gpa'])}")
        print(f"GPA values (first 5) : {self.result['gpa_values'][:5]}")
        print(f"Students studying > 4 hrs : {len(self.result['hard_workers'])}")
        print("-" * 30)


#result_saver
class ResultSaver:
    def __init__(self, result, output_folder):
        self.result = result
        self.output_folder = output_folder

    def save_json(self):
        print("Saving result to JSON file ...")
        try:
            filename = os.path.join(self.output_folder, "result.json")
            with open(filename, mode = 'w', encoding = 'utf-8') as f:
                json.dump(self.result, f, indent=4)
            print("Result saved successfully.\n")
        except IOError as e:
            print(f"Error: Could not write to file '{self.filename}'. {e}\n")




#main
def main():
    fm = FileManager("dataset_students.csv")
    if not fm.check_filename():
        print('Stopping program.')
        return
    fm.create_output_folder()

    dl = DataLoader("dataset_students.csv")
    students = dl.load()
    dl.preview()

    da = DataAnalyser(students)
    result = da.analyze()
    da.print_result()

    rs = ResultSaver(result, "output_1")
    rs.save_json()

if __name__ == "__main__":
    main()