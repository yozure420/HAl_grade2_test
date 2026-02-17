USERS = [
    {'id':'a','password':'aaa'},
    {'id':'b','password':'bbb'},
    {'id':'c','password':'ccc'}
]

from flask import Flask,render_template,redirect,url_for,request,flash,session
app = Flask(__name__)
app.secret_key = 'www'
@app.route("/")
def index():
    return render_template('index.html')

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        user_id = request.form.get('user_id')
        password = request.form.get('password')
        if not user_id:
            flash("IDは??ねぇ、IDは????")
            return redirect(url_for('login'))
        elif not password:
            flash("パスワード入れろやあぁぁ!!!")
            return redirect(url_for('login'))
        else:
            user = [i for i in USERS if i['id'] == user_id and i['password'] == password]
            if user:
                session['user_id'] = user_id
                return redirect(url_for('myPage'))
            else:
                flash('IDまたはPasswordが異なります')
                return redirect(url_for('login'))
    return render_template('login.html')

@app.route("/myPage",methods=["GET","POST"])
def myPage():
    user_id=session.get('user_id')
    if not user_id:
        flash('ログインしてください')
        return redirect(url_for('login'))
    else:
        return render_template('myPage.html',user_id=user_id)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run('0.0.0.0',80,True) 