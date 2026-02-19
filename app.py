from flask import Flask, render_template, request, redirect, url_for
import os
from asciiGen import imageToAscii
app = Flask(__name__)

UPLOAD_FOLDER = os.path.dirname(__file__)
app.config['UPLOAD_FOLDER1'] = UPLOAD_FOLDER + "/static/input"
app.config['UPLOAD_FOLDER2'] = UPLOAD_FOLDER + "/static/output"
ALLOWED_EXTENSIONS = set(['png', 'jpg', 'jpeg'])

@app.route('/')
@app.route('/home')
def home():
    return render_template('main.html')

@app.route('/upload', methods=['POST', 'GET'])
def upload():
    if request.method == 'POST':
        file = request.files['image']
        file.filename = "input.jpg"
        f = os.path.join(app.config['UPLOAD_FOLDER1'], file.filename)
        file.save(f)
        o = os.path.join(app.config['UPLOAD_FOLDER2'], "Output.txt")
        imageToAscii(f, o)

        return redirect(url_for('show'))

    return render_template('upload.html')

@app.route('/show', methods=['GET', 'POST'])
def show():
    if request.method == 'GET':
        return render_template('show.html')