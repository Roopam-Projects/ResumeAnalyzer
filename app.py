from flask import Flask, request, render_template_string
import pdfplumber

app = Flask(__name__)

skills = [
    'python',
    'html',
    'css',
    'javascript',
    'flask',
    'mysql',
    'pandas',
    'numpy',
    'opencv',
    'git',
    'github'
]

@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        file = request.files['resume']

        text = ""

        with pdfplumber.open(file) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text.lower()

        found_skills = []

        for skill in skills:

            if skill in text:
                found_skills.append(skill)

        ats_score = len(found_skills) * 10

        if ats_score > 100:
            ats_score = 100

        result = f"""
        Skills Found: {', '.join(found_skills)}

        ATS Score: {ats_score}%
        """

    html = '''

    <!DOCTYPE html>

    <html>

    <head>

        <title>Smart Resume Analyzer</title>

        <style>

            body{
                background:#0f172a;
                color:white;
                font-family:Arial;
                text-align:center;
                padding:40px;
            }

            .container{
                background:#1e293b;
                padding:30px;
                width:500px;
                margin:auto;
                border-radius:15px;
                box-shadow:0 0 15px rgba(0,0,0,0.5);
            }

            input{
                padding:10px;
                margin:20px;
            }

            button{
                padding:12px 20px;
                background:#38bdf8;
                border:none;
                color:white;
                border-radius:5px;
                cursor:pointer;
                font-size:16px;
            }

            button:hover{
                background:#0ea5e9;
            }

            h1{
                color:#38bdf8;
            }

            .result{
                margin-top:20px;
                background:#334155;
                padding:15px;
                border-radius:10px;
                white-space:pre-line;
            }

        </style>

    </head>

    <body>

        <div class="container">

            <h1>📄 Smart Resume Analyzer</h1>

            <form method="POST" enctype="multipart/form-data">

                <input type="file" name="resume" required>

                <br>

                <button type="submit">
                    Analyze Resume
                </button>

            </form>

            {% if result %}

            <div class="result">

                <h2>{{ result }}</h2>

            </div>

            {% endif %}

        </div>

    </body>

    </html>

    '''

    return render_template_string(html, result=result)

if __name__ == '__main__':
    app.run(debug=True)