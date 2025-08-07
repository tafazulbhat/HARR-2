from flask import Flask, jsonify,render_template,request,redirect, url_for
import pickle
import numpy as np
import pyodbc
from flask import session


from models import Students
from models import StudentsAcademic

app=Flask(__name__)
app.secret_key="harrai_secret_key"


connection_string = (
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=DESKTOP-LLSGT0D\SQLEXPRESS;'
    'DATABASE=HARR_PROJECT;'
    'Trusted_Connection=yes;'
)
app.secret_key = 'harrai_secret_key'

@app.route('/test-db')
def test_db():
    try:
        conn = pyodbc.connect(connection_string, timeout=5)
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        conn.close()
        return f"✅ Connection successful! Result: {result[0]}"
    except Exception as e:
        return f"❌ Connection failed: {e}"


#home page
@app.route('/')
def home():
     return render_template('index.html')
 
#simple riasec test
@app.route('/riasec')
def riasec():
     return render_template('personality/riasec.html')
 
#simple mbti test
@app.route('/mbti')
def mbti():
     return render_template('personality/mbti.html')
 
#simple gardener test
@app.route('/gardener')
def gardener():
     return render_template('personality/gardener.html')

#simple gardener test
@app.route('/team')
def team():
     return render_template('team.html')

@app.route('/')
def index():
    return render_template('index.html')



#simple academic test 
@app.route('/academic_instructions', methods=["GET", "POST"])
def academic_instructions():
    if request.method == "POST":
        
        s = Students()
        s.name = request.form.get('name')
        s.age = request.form.get('age')
        s.gender = request.form.get('gender')
        s.email = request.form.get('email')
        s.phone = request.form.get('phone')
        s.grade_level = request.form.get('grade')

        session['student_info'] = {
            'name': request.form.get('name'),
            'age': request.form.get('age'),
            'gender': request.form.get('gender'),
            'email': request.form.get('email'),
            'phone': request.form.get('phone'),
            'grade': request.form.get('grade')
        }

        return redirect(url_for('SimpleAcademic'))
        
    return render_template('academics/instructions.html')

@app.route('/SimpleAcademic', methods=["GET", "POST"])
def SimpleAcademic():
    student_info = session.get('student_info', {})
    if request.method == "POST":
        

        sa = StudentsAcademic()
        sa.math = int(request.form.get('math_score', 0))
        sa.language = int(request.form.get('language_score', 0))
        sa.science = int(request.form.get('science_score', 0))
        sa.social_science = int(request.form.get('social_score', 0))
        sa.cs_science = int(request.form.get('cs_score', 0))
        sa.physical_education = int(request.form.get('pe_score', 0))
        sa.percentage = int(request.form.get('percentage', 0))

        sa.logical_reasoning = int(request.form.get('logic', 0))
        sa.verbal_reasoning = int(request.form.get('verbal', 0))
        sa.creativity = int(request.form.get('creative', 0))
        sa.analytical = int(request.form.get('analytical', 0))
        sa.leadership = int(request.form.get('leadership', 0))
        sa.problem_solving = request.form.get('problem','')
        sa.decision_making = request.form.get('decision','' )
        sa.social_skills = request.form.get('social_skills', )
        sa.subject_of_interest = request.form.get('subject', '')
        sa.hobby = request.form.get('hobby', '')
        sa.sports_participation = request.form.get('sports', '')

        sa.med_score = round((0.1 * sa.math) + (0.35 * sa.science) + (0.1 * sa.language) + (0.05 * sa.social_science) +
                             (0.1 * sa.cs_science) + (0.1 * sa.logical_reasoning) + (0.05 * sa.creativity) +
                             (0.05 * sa.analytical) + (0.05 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        sa.non_med_score = round((0.25 * sa.math) + (0.2 * sa.science) + (0.05 * sa.language) + (0.05 * sa.social_science) +
                                 (0.15 * sa.cs_science) + (0.1 * sa.logical_reasoning) + (0.05 * sa.creativity) +
                                 (0.05 * sa.analytical) + (0.05 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        sa.commerce_score = round((0.2 * sa.math) + (0.05 * sa.science) + (0.1 * sa.language) + (0.15 * sa.social_science) +
                                  (0.1 * sa.cs_science) + (0.1 * sa.logical_reasoning) + (0.05 * sa.creativity) +
                                  (0.15 * sa.analytical) + (0.05 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        sa.arts_score = round((0.05 * sa.math) + (0.05 * sa.science) + (0.15 * sa.language) + (0.25 * sa.social_science) +
                              (0.05 * sa.cs_science) + (0.05 * sa.logical_reasoning) + (0.15 * sa.creativity) +
                              (0.05 * sa.analytical) + (0.15 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        # Find top 2 recommendations
        best_score = {
            "Medical": sa.med_score,
            "Non-Medical": sa.non_med_score,
            "Commerce": sa.commerce_score,
            "Arts": sa.arts_score
        }
        best_stream = max(best_score, key=best_score.get)
        second_best_stream = sorted(best_score.items(), key=lambda x: x[1], reverse=True)[1][0]

        # Save results in session
        session['academic_result'] = {
            'recommended': best_stream,
            'second': second_best_stream,
            "Medical": sa.med_score,
            "Non-Medical": sa.non_med_score,
            "Commerce": sa.commerce_score,
            "Arts": sa.arts_score,
            "math": sa.math,
            "language": sa.language,
            "science": sa.science,
            "social_science": sa.social_science,
            "cs_science": sa.cs_science,
            "physical_education": sa.physical_education,
            "percentage": sa.percentage,
            "logical_reasoning": sa.logical_reasoning,
            "verbal_reasoning": sa.verbal_reasoning,
            "creativity": sa.creativity,
            "analytical": sa.analytical,
            "leadership": sa.leadership,
            "problem_solving": sa.problem_solving,
            "decision_making": sa.decision_making,
            "social_skills": sa.social_skills,
            "subject_of_interest": sa.subject_of_interest,
            "hobby": sa.hobby,
            "sports_participation": sa.sports_participation
        }

        return redirect(url_for('submitAcademic'))

    return render_template('academics/SimpleAcademic.html',student_info=student_info)

@app.route('/submitAcademic')
def submitAcademic():
    data = {
        **session.get('student_info', {}),
        **session.get('academic_result', {}),
    
        
    }
    try:
        conn = pyodbc.connect(connection_string)
        cursor = conn.cursor()

        insert_query = '''
            INSERT INTO StudentsAcademic (
                name, age, gender, email, phone, grade_level,
                math, language, science, social_science, cs_science, physical_education, percentage,
                logical_reasoning, verbal_reasoning, creativity, analytical, leadership,
                problem_solving, decision_making, social_skills, subject_of_interest, hobby, sports_participation,
                med_score, non_med_score, commerce_score, arts_score,
                recommended_field, SECOND_FEILD
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''

        cursor.execute(insert_query, (
            data.get('name'), data.get('age'), data.get('gender'), data.get('email'), data.get('phone'), data.get('grade'),
            data.get('math'),data.get('science'), data.get('language') , data.get('social_science'), data.get('cs_science'),
            data.get('physical_education'), data.get('percentage'),
            data.get('logical_reasoning'), data.get('verbal_reasoning'), data.get('creativity'), data.get('analytical'), data.get('leadership'),
            data.get('problem_solving'), data.get('decision_making'), data.get('social_skills'),
            data.get('subject_of_interest'), data.get('hobby'), data.get('sports_participation'),
            data.get('Medical'), data.get('Non-Medical'),data.get('Arts'), data.get('Commerce'), 
            data.get('recommended'), data.get('second')
        ))

        conn.commit()
        conn.close()

    except Exception as e:
        return f"❌ Failed to insert into DB: {e}"
    
    
    
    
    return render_template('academics/submitAcademic.html', data=data)

#Holistic test 
@app.route('/holistic')
def holistic():
     return render_template('holistics/holistic.html')

@app.route('/holistic_instructions', methods=["GET", "POST"])
def holistic_instructions():
    if request.method == "POST":
        
        s = Students()
        s.name = request.form.get('name')
        s.age = request.form.get('age')
        s.gender = request.form.get('gender')
        s.email = request.form.get('email')
        s.phone = request.form.get('phone')
        s.grade_level = request.form.get('grade')

        session['student_info'] = {
            'name': request.form.get('name'),
            'age': request.form.get('age'),
            'gender': request.form.get('gender'),
            'email': request.form.get('email'),
            'phone': request.form.get('phone'),
            'grade': request.form.get('grade')
        }

        return redirect(url_for('SimpleAcademicHolistic'))
        
    return render_template('holistics/instructions.html')
     
 
@app.route('/SimpleAcademicHolistic', methods=["GET", "POST"])
def SimpleAcademicHolistic():
    student_info = session.get('student_info', {})
    if request.method == "POST":
        

        sa = StudentsAcademic()
        sa.math = int(request.form.get('math_score', 0))
        sa.language = int(request.form.get('language_score', 0))
        sa.science = int(request.form.get('science_score', 0))
        sa.social_science = int(request.form.get('social_score', 0))
        sa.cs_science = int(request.form.get('cs_score', 0))
        sa.physical_education = int(request.form.get('pe_score', 0))
        sa.percentage = int(request.form.get('percentage', 0))

        sa.logical_reasoning = int(request.form.get('logic', 0))
        sa.verbal_reasoning = int(request.form.get('verbal', 0))
        sa.creativity = int(request.form.get('creative', 0))
        sa.analytical = int(request.form.get('analytical', 0))
        sa.leadership = int(request.form.get('leadership', 0))
        sa.problem_solving = request.form.get('problem','')
        sa.decision_making = request.form.get('decision','' )
        sa.social_skills = request.form.get('social_skills', )
        sa.subject_of_interest = request.form.get('subject', '')
        sa.hobby = request.form.get('hobby', '')
        sa.sports_participation = request.form.get('sports', '')

        sa.med_score = round((0.1 * sa.math) + (0.35 * sa.science) + (0.1 * sa.language) + (0.05 * sa.social_science) +
                             (0.1 * sa.cs_science) + (0.1 * sa.logical_reasoning) + (0.05 * sa.creativity) +
                             (0.05 * sa.analytical) + (0.05 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        sa.non_med_score = round((0.25 * sa.math) + (0.2 * sa.science) + (0.05 * sa.language) + (0.05 * sa.social_science) +
                                 (0.15 * sa.cs_science) + (0.1 * sa.logical_reasoning) + (0.05 * sa.creativity) +
                                 (0.05 * sa.analytical) + (0.05 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        sa.commerce_score = round((0.2 * sa.math) + (0.05 * sa.science) + (0.1 * sa.language) + (0.15 * sa.social_science) +
                                  (0.1 * sa.cs_science) + (0.1 * sa.logical_reasoning) + (0.05 * sa.creativity) +
                                  (0.15 * sa.analytical) + (0.05 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        sa.arts_score = round((0.05 * sa.math) + (0.05 * sa.science) + (0.15 * sa.language) + (0.25 * sa.social_science) +
                              (0.05 * sa.cs_science) + (0.05 * sa.logical_reasoning) + (0.15 * sa.creativity) +
                              (0.05 * sa.analytical) + (0.15 * sa.verbal_reasoning) + (0.05 * sa.leadership), 3)

        # Find top 2 recommendations
        best_score = {
            "Medical": sa.med_score,
            "Non-Medical": sa.non_med_score,
            "Commerce": sa.commerce_score,
            "Arts": sa.arts_score
        }
        best_stream = max(best_score, key=best_score.get)
        second_best_stream = sorted(best_score.items(), key=lambda x: x[1], reverse=True)[1][0]

        # Save results in session
        session['academic_result'] = {
            'recommended': best_stream,
            'second': second_best_stream,
            "Medical": sa.med_score,
            "Non-Medical": sa.non_med_score,
            "Commerce": sa.commerce_score,
            "Arts": sa.arts_score,
            "math": sa.math,
            "language": sa.language,
            "science": sa.science,
            "social_science": sa.social_science,
            "cs_science": sa.cs_science,
            "physical_education": sa.physical_education,
            "percentage": sa.percentage,
            "logical_reasoning": sa.logical_reasoning,
            "verbal_reasoning": sa.verbal_reasoning,
            "creativity": sa.creativity,
            "analytical": sa.analytical,
            "leadership": sa.leadership,
            "problem_solving": sa.problem_solving,
            "decision_making": sa.decision_making,
            "social_skills": sa.social_skills,
            "subject_of_interest": sa.subject_of_interest,
            "hobby": sa.hobby,
            "sports_participation": sa.sports_participation
        }

        return redirect(url_for('improvementIndex'))

    return render_template('holistics/SimpleAcademicHolistic.html',student_info=student_info)


@app.route('/improvementIndex', methods=["GET", "POST"])
def improvementIndex():
    student_info = session.get('student_info', {})
    if request.method == "POST":
        
        y_math_score = int(request.form.get('y_math_score', 0))
        y_science_score = int(request.form.get('y_science_score', 0))
        y_language_score = int(request.form.get('y_language_score', 0))
        y_social_score = int(request.form.get('y_social_score', 0))
        y_cs_score = int(request.form.get('y_cs_score', 0))
        y_pe_score = int(request.form.get('y_pe_score', 0))
        y_percentage = int(request.form.get('y_percentage', 0))

        z_math_score = int(request.form.get('z_math_score', 0))
        z_science_score = int(request.form.get('z_science_score', 0))
        z_language_score = int(request.form.get('z_language_score', 0))
        z_social_score = int(request.form.get('z_social_score', 0))
        z_cs_score = int(request.form.get('z_cs_score', 0))
        z_pe_score = int(request.form.get('z_pe_score', 0))
        z_percentage = int(request.form.get('z_percentage', 0))
        
        
        session['improvement_scores'] = {
            'y_math_score': y_math_score,
            'y_science_score': y_science_score,
            'y_language_score': y_language_score,
            'y_social_score': y_social_score,
            'y_cs_score': y_cs_score,
            'y_pe_score': y_pe_score,
            'y_percentage': y_percentage,
            'z_math_score': z_math_score,
            'z_science_score': z_science_score,
            'z_language_score': z_language_score,
            'z_social_score': z_social_score,
            'z_cs_score': z_cs_score,
            'z_pe_score': z_pe_score,
            'z_percentage': z_percentage
        }
        return redirect(url_for('riasecHolistic'))
    return render_template('holistics/improvementIndex.html')




@app.route('/riasecHolistic', methods=["GET", "POST"])
def riasecHolistic():
    if request.method == "POST":
        session['riasec_result'] = {
            'R': int(request.form.get('score_R')),
            'I': int(request.form.get('score_I')),
            'A': int(request.form.get('score_A')),
            'S': int(request.form.get('score_S')),
            'E': int(request.form.get('score_E')),
            'C': int(request.form.get('score_C')),
            'top_code': request.form.get('top_code')
        }

        return redirect(url_for('mbtiHolistic'))

    return render_template('holistics/riasecHolistic.html')

@app.route('/mbtiHolistic', methods=["GET", "POST"])
def mbtiHolistic():
    if request.method == "POST":
        mbti_type = request.form.get("mbti_type")

        # Safely parse each field with fallback to 0
        session["mbti_result"] = {
            "type": mbti_type,
            "E": int(request.form.get("score_E", 0)),
            "I": int(request.form.get("score_I", 0)),
            "S": int(request.form.get("score_S", 0)),
            "N": int(request.form.get("score_N", 0)),
            "T": int(request.form.get("score_T", 0)),
            "F": int(request.form.get("score_F", 0)),
            "J": int(request.form.get("score_J", 0)),
            "P": int(request.form.get("score_P", 0))
        }

        return redirect(url_for("gardenerHolistic"))

    return render_template("holistics/mbtiHolistic.html")

@app.route("/gardenerHolistic", methods=["GET", "POST"])
def gardenerHolistic():
    if request.method == "POST":
        intelligences = ["Linguistic", "Logical", "Spatial", "Bodily", "Musical",
                         "Interpersonal", "Intrapersonal", "Naturalistic"]

        scores = {i: int(request.form.get(i, 0)) for i in intelligences}
        top = request.form.get("top_intelligence")

        session["gardner_result"] = {
            "scores": scores,
            "top": top
        }

        return redirect(url_for("submitAcademicHolistic"))

    return render_template("holistics/gardenerHolistic.html")



@app.route('/submitAcademicHolistic')
def submitAcademicHolistic():
    
    
    data = {
        **session.get('student_info', {}),
        **session.get('academic_result', {}),
        **session.get('improvement_scores', {}),
        **session.get('riasec_result', {}),
        **session.get('mbti_result', {}),
        **session.get('gardner_result', {}),
        **session.get('student_data', {})
        
    
    }
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
        
    with open("label.pkl", "rb") as f:
        label = pickle.load(f)
        
    academic = session.get("academic_result", {})
    improvement = session.get("improvement_scores", {})
    riasec = session.get("riasec_result", {})
    mbti = session.get("mbti_result", {})
    gardner = session.get("gardner_result", {})
    
    input_dict = {
    'Career Fit Score for Medical Science (0-100)': float(academic.get("med_score", 0)),
    'Career Fit Score for Non-Medical Science (0-100)': float(academic.get("non_med_score", 0)),
    'Career Fit Score for Commerce (0-100)': float(academic.get("com_score", 0)),
    'Career Fit Score for Arts (0-100)': float(academic.get("arts_score", 0)),

    'R': float(riasec.get("R", 0)),
    'I': float(riasec.get("I", 0)),
    'A': float(riasec.get("A", 0)),
    'S': float(riasec.get("S", 0)),
    'E': float(riasec.get("E", 0)),
    'C': float(riasec.get("C", 0)),

    'E.1': float(mbti.get("E", 0)),
    'I.1': float(mbti.get("I", 0)),
    'S.1': float(mbti.get("S", 0)),
    'N': float(mbti.get("N", 0)),
    'T': float(mbti.get("T", 0)),
    'F': float(mbti.get("F", 0)),
    'J': float(mbti.get("J", 0)),
    'P': float(mbti.get("P", 0)),

    'Natural': float(gardner.get("scores", {}).get("Naturalistic", 0)),
    'Linguistic': float(gardner.get("scores", {}).get("Linguistic", 0)),
    'Logical': float(gardner.get("scores", {}).get("Logical", 0)),
    'Bodily': float(gardner.get("scores", {}).get("Bodily", 0)),
    'Intrapersonal': float(gardner.get("scores", {}).get("Intrapersonal", 0)),
    'Interpersonal': float(gardner.get("scores", {}).get("Interpersonal", 0)),
    'Spatial': float(gardner.get("scores", {}).get("Spatial", 0)),
    'Musical': float(gardner.get("scores", {}).get("Musical", 0)),

    
   

    }
    input_array = np.array([list(input_dict.values())])
    prediction = model.predict(input_array)
    prediction_label = prediction[0] 
    predicted_class_label = label.inverse_transform([prediction])[0]
    
    # ✅ Safely convert to string

    
    session['predicted_stream'] = str(predicted_class_label) 
    
    try:
        conn = pyodbc.connect(connection_string)
        cursor = conn.cursor()

        insert_query = '''
            INSERT INTO StudentsAcademic (
                name, age, gender, email, phone, grade_level,
                math, language, science, social_science, cs_science, physical_education, percentage,
                logical_reasoning, verbal_reasoning, creativity, analytical, leadership,
                problem_solving, decision_making, social_skills, subject_of_interest, hobby, sports_participation,
                med_score, non_med_score, commerce_score, arts_score,
                recommended_field, SECOND_FEILD
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''

        cursor.execute(insert_query, (
            data.get('name'), data.get('age'), data.get('gender'), data.get('email'), data.get('phone'), data.get('grade'),
            data.get('math'),data.get('science'), data.get('language') , data.get('social_science'), data.get('cs_science'),
            data.get('physical_education'), data.get('percentage'),
            data.get('logical_reasoning'), data.get('verbal_reasoning'), data.get('creativity'), data.get('analytical'), data.get('leadership'),
            data.get('problem_solving'), data.get('decision_making'), data.get('social_skills'),
            data.get('subject_of_interest'), data.get('hobby'), data.get('sports_participation'),
            data.get('Medical'), data.get('Non-Medical'),data.get('Arts'), data.get('Commerce'), 
            data.get('recommended'), data.get('second')
        ))

        conn.commit()
        conn.close()

    except Exception as e:
        return f"❌ Failed to insert into DB: {e}"
    
    return render_template('holistics/submitAcademicHolistic.html', data=data)



@app.route('/harres',methods=["GET", "POST"])
def harres():
    if request.method == "POST":
    
        name = request.form.get('name')
        student_id = request.form.get('id')

        if not name or not student_id:
            msg="error : Name and ID are required"

        try:
            conn = pyodbc.connect(connection_string)
            cursor = conn.cursor()

            query = "SELECT * FROM StudentsERP WHERE Name = ? AND Student_ID = ?"
            cursor.execute(query, (name, student_id))
            row = cursor.fetchone()
        
            
            query2 = "SELECT * FROM improvementERP WHERE Name = ? AND Student_ID = ?"
            cursor.execute(query2, (name, student_id))
            row2 = cursor.fetchone()
            conn.close()
            
            if row and row2:
                session['Student_ID'] = student_id
                session['Name'] = name
                
                session['student_data'] = {
                    "name": row.Name,
                    "id": row.Student_ID,
                    "age": row.Age,
                    "gender": row.Gender,
                    "math": row.Mathematics_Score,
                    "science": row.Science_Score,
                    "language": row.Language_Score,
                    "social_science": row.Social_Science_Score,
                    "cs_science": row.Computer_Science_Score,
                    "physical_education": row.Marks_in_PE,
                    "percentage": row.Percentage,
                    "subject_of_interest": row.Favorite_Subjects,
                    "hobby": row.Hobbies,
                    "sports_participation": row.Sports_Participation,
                    "logical_reasoning": row.Logical_Reasoning_Score,
                    "verbal_reasoning": row.Verbal_Reasoning_Score,
                    "creativity": row.Creativity_Score,
                    "analytical": row.Analytical_Skills_Score,
                    "leadership": row.Leadership_Skills_Score,
                    "problem_solving": row.Problem_Solving_Skills,
                    "decision_making": row.Decision_Making_Skills,
                    "social_skills": row.Social_Skills,
                    "y_math_score": row2.Y_Mathematics_Score,
                    "y_science_score": row2.Y_Science,
                    "y_language_score": row2.Y_Language,
                    "y_social_score": row2.Y_Social_Science,
                    "y_cs_score": row2.Y_Computer_Science_Score,
                    
                    
                    "z_math_score": row2.Z_Mathematics_Score,
                    "z_science_score": row2.Z_Science,
                    "z_language_score": row2.Z_Language,
                    "z_social_score": row2.Z_Social_Science,
                    "z_cs_score": row2.Z_Computer_Science,
                   
                    
                    
                    
                
                    
                }
                return redirect(url_for('fetchedData'))
            return render_template("holistics/harres.html", message="Student not found.")
        except Exception as e:
            return f"❌ Failed : {e}"
    return render_template("holistics/harres.html")

@app.route('/fetchedData',methods=["GET", "POST"])
def fetchedData():
    return render_template("holistics/fetchedData.html", data=session.get('student_data', {}))
    
    
if __name__=='__main__':
    app.run(debug=True)