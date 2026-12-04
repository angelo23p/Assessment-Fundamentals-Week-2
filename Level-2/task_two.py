from datetime import date


#####
#
# COPY YOUR CODE FROM LEVEL 1 BELOW
#
#####
current_year = date.today().year

type_tests = ['multiple-choice','technical','presentation']

class Trainee:
    def __init__(self, name:str ,email:str, 
                date_of_birth: date,
                assessments: list[Assessment] | None = None):
        self.name = name
        self.email = email
        self.date_of_birth = date_of_birth
        if assessments is None:
            self.assessments = []
        else:
            self.assessments = assessments
            

    def get_age(self) -> int:
        today = date.today()

        age = today.year - self.date_of_birth.year

        birthday = (self.date_of_birth.month, self.date_of_birth.day)
        current_day_month = (today.month, today.day)

        if current_day_month < birthday:
            age -= 1

        return age

    def add_assessment(self, assessment:Assessment):
        
        if not isinstance(assessment, Assessment):
                    raise TypeError('Inavlid Score')
        
        self.assessments.append(assessment)

    def get_assessment(self, name:str) -> Assessment | None:
        for assessment in self.assessments:
            if assessment.name == name:
                return assessment
        
        return None

    def get_assessment_of_type(self, type: str) -> list[Assessment]:
        if isinstance(type_tests, Assessment):
            return list(type)
        
        

class Assessment:
    def __init__(self, name:str, type: str, score: float):
        self.name = name
        self.type = type
        self.score = score

        if self.type not in type_tests:
            raise ValueError('This is not one of the Assesment types try again!!')

        if not 0 <= self.score <= 100:
            raise ValueError('This is not within the range of the Assessment')

#####
#
# COPY YOUR CODE FROM LEVEL 1 ABOVE
#
#####

class MultipleChoiceAssessment(Assessment):
    def __init__(self, name, score):
        super().__init__(name, 'multiple-choice' ,score)

    def calculate_score(self) -> float:
        return self.score * 0.7
    

class TechnicalAssessment(Assessment):
    def __init__(self, name, score):
        super().__init__(name, 'technical' ,score)

    def calculate_score(self) -> float:
        return self.score * 1

class PresentationAssessment(Assessment):
    def __init__(self, name, score):
        super().__init__(name, 'presentation' ,score)

    def calculate_score(self) -> float:
        return self.score * 0.6


if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(MultipleChoiceAssessment(
        "Python Basics", 90.1))
    trainee.add_assessment(TechnicalAssessment(
        "Python Data Structures", 67.4))
    trainee.add_assessment(MultipleChoiceAssessment("Python OOP", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))
