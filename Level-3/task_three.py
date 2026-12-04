from datetime import date
current_year = date.today().year


#####
#
# COPY YOUR CODE FROM LEVEL 2 BELOW
#
#####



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

#####
#
# COPY YOUR CODE FROM LEVEL 2 ABOVE
#
#####


class Question:

    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        self.question = question
        self.chosen_answer = chosen_answer
        self.correct_answer = correct_answer


class Quiz:

    def __init__(self, questions: list, name: str, type: str):
        self.questions = questions
        self.name = name
        self.type = type


class Marking:

    def __init__(self, quiz: Quiz) -> None:
        self._quiz = quiz

    def mark(self) -> int:
        total = 0
        for question in self._quiz.questions:
            if question.chosen_answer == question.correct_answer:
                total += 1

        if len(self._quiz.questions) == 0:
            return 0
        
        result = round((total/(len(self._quiz.questions))) * 100)
        
        return result

    def generate_assessment(self) -> Assessment:
        score = self.mark()
        if self._quiz.type == 'multiple-choice':
            return MultipleChoiceAssessment(self._quiz.name, score)
        elif self._quiz.type == 'technical':
            return TechnicalAssessment(self._quiz.name, score)
        elif self._quiz.type == 'presentation':
            return PresentationAssessment(self._quiz.name, score)


            



if __name__ == "__main__":
    # Example questions and quiz
    questions = [
        Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
        Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
        Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
        Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
        Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
    ]
    quiz = Quiz(questions, "Maths Quiz", "multiple-choice")

    # Add an implementation for the Marking class below to test your code
