from flask import Flask, render_template, request

app = Flask(__name__)

questions_choices = {
    "q1": 5, "q2": 8, "q3": 5, "q4": 5, "q5": 5, "q6": 5,
    "q7": 5, "q7_1": 6, "q7_2": 7, "q8": 2, "q8_1": 6,
    "q9": 6, "q9_1": 5, "q9_2": 5, "q10": 5, "q11": 3,
    "q12": 2, "q13": 6, "q14": 2, "q15": 5, "q16": 5, "q17": 6
}

results = {q: [0]*num for q, num in questions_choices.items()}

@app.route('/', methods=['GET', 'POST'])
def survey():
    if request.method == 'POST':
        for q in questions_choices.keys():
            ans = request.form.get(q)
            if ans:
                try:
                    idx = int(ans) - 1
                    if 0 <= idx < questions_choices[q]:
                        results[q][idx] += 1
                except:
                    pass
        return show_results()
    return render_template('survey.html', questions_choices=questions_choices)

def show_results():
    res_html = "<html><head><meta charset='UTF-8'><title>설문 결과</title></head><body>"
    res_html += "<h2>설문 결과</h2><ul>"
    for q, counts in results.items():
        res_html += f"<li>{q} 선택지별 응답 수: {counts}</li>"
    res_html += "</ul><a href='/'>다른 응답 제출하기</a></body></html>"
    return res_html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
