from flask import Flask,render_template,request

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/count",methods=["POST"])
def calculate():
    word=request.form.get("word")
    word.lower()
    vowels=0
    for i in word:
        if(i=="a" or i=="e" or i=="i" or i=="o" or i=="u"):
            vowels+=1
    return render_template("index.html",vowels=vowels)
if __name__=="__main__":
    app.run(debug=True)