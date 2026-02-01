class Student:
    def __init__(self, student_id, name, class_name):
        self.student_id = student_id
        self.name = name
        self.class_name = class_name
        self.marks = []
    
    def add_marks(self, mark):
        self.marks.append(mark)
        
    def calculate_average(self):
        avg = sum(self.marks) / len(self.marks)
        return avg
        def get_grade(self):
    
    avg = self.calculate_average()
        
    if avg >= 80:
            return "A"
    elif avg >= 70:
            return "B"
        else:
            return "F"
    
