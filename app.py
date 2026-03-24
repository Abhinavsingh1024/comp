import os
import uuid
import difflib # <-- NEW: Import difflib
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from matching.similarity_engine import compute_combined_similarity

app = Flask(__name__)
UPLOAD_FOLDER = 'test_files'
ALLOWED_EXTENSIONS = {'py', 'cpp', 'c', 'js', 'java', 'txt'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file1 = request.files.get('file1')
        file2 = request.files.get('file2')

        if not file1 or not file2 or file1.filename == '' or file2.filename == '':
            return jsonify({"success": False, "error": "Both files are required."}), 400
            
        if not (allowed_file(file1.filename) and allowed_file(file2.filename)):
            return jsonify({"success": False, "error": "Invalid file type. Please upload code files."}), 400

        filename1 = f"{uuid.uuid4().hex}_{secure_filename(file1.filename)}"
        filename2 = f"{uuid.uuid4().hex}_{secure_filename(file2.filename)}"

        path1 = os.path.join(UPLOAD_FOLDER, filename1)
        path2 = os.path.join(UPLOAD_FOLDER, filename2)
        
        file1.save(path1)
        file2.save(path2)

        try:
            with open(path1, 'r', encoding='utf-8') as f1, open(path2, 'r', encoding='utf-8') as f2:
                content1 = f1.read()
                content2 = f2.read()

            scores = compute_combined_similarity(path1, path2, lexical_weight=0.4)

            # NEW: Calculate Diff Opcodes for Exact Match Highlighting
            matcher = difflib.SequenceMatcher(None, content1.splitlines(), content2.splitlines())
            opcodes = matcher.get_opcodes()

            if os.path.exists(path1): os.remove(path1)
            if os.path.exists(path2): os.remove(path2)

            return jsonify({
                "success": True,
                "scores": scores,
                "code1": content1,
                "code2": content2,
                "opcodes": opcodes, # Send opcodes to frontend
                "filename1": secure_filename(file1.filename),
                "filename2": secure_filename(file2.filename)
            })
            
        except Exception as e:
            if os.path.exists(path1): os.remove(path1)
            if os.path.exists(path2): os.remove(path2)
            return jsonify({"success": False, "error": str(e)}), 500

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)