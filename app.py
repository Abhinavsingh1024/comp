import os
from flask import Flask, render_template, request
from matching.similarity_engine import compute_combined_similarity

app = Flask(__name__)

# Ensure the upload folder exists
UPLOAD_FOLDER = 'test_files'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get files from the HTML form
        file1 = request.files['file1']
        file2 = request.files['file2']

        if file1 and file2:
            # Save files temporarily to run the engine
            path1 = os.path.join(UPLOAD_FOLDER, file1.filename)
            path2 = os.path.join(UPLOAD_FOLDER, file2.filename)
            file1.save(path1)
            file2.save(path2)

            # Calculate similarity using your existing engine
            # Uses 40% Lexical and 60% Semantic weight as per your test script
            score = compute_combined_similarity(path1, path2, lexical_weight=0.4)

            return f"<h1>Similarity Result</h1><p>The combined similarity score is: <b>{score}%</b></p><a href='/'>Go Back</a>"

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)