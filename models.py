class Students:
    def __init__(self):
        self._name = ""
        self._age = 0
        self._gender = ""
        self._email = ""
        self._phone = ""
        self._grade_level = ""

    # name
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value.strip()

    # age
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        self._age = value
       
    # gender
    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        self._gender = value.strip()

    # email
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value.strip()

    # phone
    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value.strip()

    # grade_level
    @property
    def grade_level(self):
        return self._grade_level

    @grade_level.setter
    def grade_level(self, value):
        self._grade_level = value.strip()


class StudentsAcademic:
    def __init__(self):
        self._math = 0
        self._science = 0
        self._language = 0
        self._social_science = 0
        self._cs_science = 0
        self._physical_education = 0
        self._percentage = 0
        
        self._logical_reasoning = 0
        self._verbal_reasoning = 0
        self._creativity = 0
        self._analytical = 0
        self._leadership = 0
        self._problem_solving = 0
        self._decision_making = 0
        self._social_skills = 0
        self._subject_of_interest = ""
        self._hobby = ""
        self._sports_participation = ""
        
        self._med_score = 0
        self._non_med_score = 0 
        self._commerce_score = 0
        self._arts_score = 0
        self._recommended = 0

       
    @property
    def math(self):
        return self._math

    @math.setter
    def math(self, value):
        self._math = value

    @property
    def science(self):
        return self._science

    @science.setter
    def science(self, value):
        self._science = value

    @property
    def language(self):
        return self._language

    @language.setter
    def language(self, value):
        self._language = value

    @property
    def social_science(self):
        return self._social_science

    @social_science.setter
    def social_science(self, value):
        self._social_science = value

    @property
    def cs_science(self):
        return self._cs_science

    @cs_science.setter
    def cs_science(self, value):
        self._cs_science = value

    @property
    def physical_education(self):
        return self._physical_education

    @physical_education.setter
    def physical_education(self, value):
        self._physical_education = value

    @property
    def percentage(self):
        return self._percentage

    @percentage.setter
    def percentage(self, value):
        self._percentage = value
        
    @property
    def logical_reasoning(self):
        return self._logical_reasoning

    @logical_reasoning.setter
    def logical_reasoning(self, value):
        self._logical_reasoning = value

    @property
    def verbal_reasoning(self):
        return self._verbal_reasoning

    @verbal_reasoning.setter
    def verbal_reasoning(self, value):
        self._verbal_reasoning = value

    @property
    def creativity(self):
        return self._creativity

    @creativity.setter
    def creativity(self, value):
        self._creativity = value

    @property
    def analytical(self):
        return self._analytical

    @analytical.setter
    def analytical(self, value):
        self._analytical = value

    @property
    def leadership(self):
        return self._leadership

    @leadership.setter
    def leadership(self, value):
        self._leadership = value

    @property
    def problem_solving(self):
        return self._problem_solving

    @problem_solving.setter
    def problem_solving(self, value):
        self._problem_solving = value

    @property
    def decision_making(self):
        return self._decision_making

    @decision_making.setter
    def decision_making(self, value):
        self._decision_making = value

    @property
    def social_skills(self):
        return self._social_skills

    @social_skills.setter
    def social_skills(self, value):
        self._social_skills = value

    @property
    def subject_of_interest(self):
        return self._subject_of_interest

    @subject_of_interest.setter
    def subject_of_interest(self, value):
        self._subject_of_interest = value

    @property
    def hobby(self):
        return self._hobby

    @hobby.setter
    def hobby(self, value):
        self._hobby = value

        

    @property
    def sports_participation(self):
        return self._sports_participation

    @sports_participation.setter
    def sports_participation(self, value):
        self._sports_participation = value
        
    @property
    def med_score(self):
        return self._med_score

    @med_score.setter
    def med_score(self, value):
        self._med_score = value

    @property
    def non_med_score(self):
        return self._non_med_score

    @non_med_score.setter
    def non_med_score(self, value):
        self._non_med_score = value

    @property
    def commerce_score(self):
        return self._commerce_score

    @commerce_score.setter
    def commerce_score(self, value):
        self._commerce_score = value

    @property
    def arts_score(self):
        return self._arts_score

    @arts_score.setter
    def arts_score(self, value):
        self._arts_score = value

    @property
    def recommended(self):
        return self._recommended

    @recommended.setter
    def recommended(self, value):
        self._recommended = value
            
