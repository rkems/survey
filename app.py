import os
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'dev-secret-key')

questions_choices = {
    "q1": 5, "q2": 8, "q3": 5, "q4": 5, "q5": 5, "q6": 5,
    "q7": 5, "q7_1": 6, "q7_2": 7, "q8": 2, "q8_1": 6,
    "q9": 6, "q9_1": 5, "q9_2": 5, "q10": 5, "q11": 3,
    "q12": 2, "q13": 6, "q14": 2, "q15": 5, "q16": 5, "q17": 6
}

main_questions = ["q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "q9", "q10", "q11", "q12", "q13", "q14", "q15", "q16", "q17"]

results = {q: [0]*num for q, num in questions_choices.items()}

def get_next_question(current_q, answers):
    current_idx = main_questions.index(current_q) if current_q in main_questions else -1
    
    if current_q == "q7":
        ans = answers.get("q7")
        if ans in [1, 2]:
            return "q7_1"
        elif ans in [4, 5]:
            return "q7_2"
    elif current_q == "q8":
        ans = answers.get("q8")
        if ans == 2:
            return "q8_1"
    elif current_q == "q9":
        ans = answers.get("q9")
        if ans in [1, 2]:
            return "q9_1"
        elif ans in [4, 5]:
            return "q9_2"
    
    if current_q in ["q7_1", "q7_2"]:
        return "q8"
    elif current_q == "q8_1":
        return "q9"
    elif current_q in ["q9_1", "q9_2"]:
        return "q10"
    
    if current_idx < len(main_questions) - 1:
        return main_questions[current_idx + 1]
    
    return None

def get_prev_question(current_q, answers):
    if current_q == "q1":
        return None
    
    if current_q in ["q7_1", "q7_2"]:
        return "q7"
    elif current_q == "q8_1":
        return "q8"
    elif current_q in ["q9_1", "q9_2"]:
        return "q9"
    
    if current_q == "q8":
        ans = answers.get("q7")
        if ans in [1, 2]:
            return "q7_1"
        elif ans in [4, 5]:
            return "q7_2"
        return "q7"
    elif current_q == "q9":
        ans = answers.get("q8")
        if ans == 2:
            return "q8_1"
        return "q8"
    elif current_q == "q10":
        ans = answers.get("q9")
        if ans in [1, 2]:
            return "q9_1"
        elif ans in [4, 5]:
            return "q9_2"
        return "q9"
    
    if current_q in main_questions:
        current_idx = main_questions.index(current_q)
        if current_idx > 0:
            return main_questions[current_idx - 1]
    
    return None

def get_question_display_name(q):
    if q.startswith("q") and "_" in q:
        parts = q.split("_")
        return f"{parts[0][1:]}-{parts[1]}번 질문"
    return f"{q[1:]}번 질문"

@app.route('/')
def start():
    session['answers'] = {}
    session['current_question'] = 'q1'
    session['history'] = []
    return redirect(url_for('question'))

@app.route('/question', methods=['GET', 'POST'])
def question():
    if 'current_question' not in session:
        return redirect(url_for('start'))
    
    current_q = session['current_question']
    answers = session.get('answers', {})
    history = session.get('history', [])
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'back':
            prev_q = get_prev_question(current_q, answers)
            if prev_q:
                if current_q in answers:
                    del answers[current_q]
                session['answers'] = answers
                session['current_question'] = prev_q
                if history and history[-1] == current_q:
                    history.pop()
                session['history'] = history
            return redirect(url_for('question'))
        
        answer = request.form.get('answer')
        if answer is not None and answer != '':
            try:
                ans_val = int(answer)
                if ans_val == 0 or (1 <= ans_val <= questions_choices[current_q]):
                    answers[current_q] = ans_val
                    session['answers'] = answers
                    
                    history.append(current_q)
                    session['history'] = history
                    
                    next_q = get_next_question(current_q, answers)
                    if next_q:
                        session['current_question'] = next_q
                        return redirect(url_for('question'))
                    else:
                        return redirect(url_for('submit'))
            except ValueError:
                pass
        
        return redirect(url_for('question'))
    
    num_choices = questions_choices[current_q]
    display_name = get_question_display_name(current_q)
    can_go_back = get_prev_question(current_q, answers) is not None
    
    total_main = len(main_questions)
    if current_q in main_questions:
        progress = main_questions.index(current_q) + 1
    else:
        parent_q = current_q.split("_")[0]
        if parent_q in main_questions:
            progress = main_questions.index(parent_q) + 1
        else:
            progress = 1
    
    return render_template('question.html', 
                         question_id=current_q,
                         display_name=display_name,
                         num_choices=num_choices,
                         can_go_back=can_go_back,
                         progress=progress,
                         total=total_main,
                         current_answer=answers.get(current_q))

@app.route('/submit')
def submit():
    answers = session.get('answers', {})
    
    for q, ans in answers.items():
        if q in questions_choices and ans != 0:
            idx = ans - 1
            if 0 <= idx < questions_choices[q]:
                results[q][idx] += 1
    
    session.clear()
    return redirect(url_for('results_page'))

@app.route('/results')
def results_page():
    return render_template('results.html', results=results, questions_choices=questions_choices)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
