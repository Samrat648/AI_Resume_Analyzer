from flask import Flask,render_template,request
import pdfplumber
from docx import Document
from ai import analyze_resume
import os

app=Flask(__name__)

UPLOAD_FOLDER="uploads"

os.makedirs(UPLOAD_FOLDER,exist_ok=True)

app.config["UPLOAD_FOLDER"]=UPLOAD_FOLDER


def extract_pdf(file):

    text=""

    with pdfplumber.open(file) as pdf:

        for page in pdf.pages:

            if page.extract_text():

                text+=page.extract_text()+"\n"

    return text


def extract_docx(file):

    doc=Document(file)

    text=""

    for para in doc.paragraphs:

        text+=para.text+"\n"

    return text


@app.route("/",methods=["GET","POST"])

def home():

    result=""

    if request.method=="POST":

        file=request.files["resume"]

        filename=file.filename

        path=os.path.join(app.config["UPLOAD_FOLDER"],filename)

        file.save(path)

        if filename.endswith(".pdf"):

            text=extract_pdf(path)

        elif filename.endswith(".docx"):

            text=extract_docx(path)

        else:

            text="Unsupported File"

        result=analyze_resume(text)

    return render_template("index.html",result=result)


if __name__=="__main__":

    app.run(debug=True)