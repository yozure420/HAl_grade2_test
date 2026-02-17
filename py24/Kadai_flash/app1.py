from flask import Flask, render_template, redirect, url_for, request, flash, session
from functools import wraps

class Auth:
    def __init__(self, user_db):
        self.users = user_db

    def authenticate(self, user_id, password):
        if not user_id or not password:
            return None
        for user in self.users:
            if user['id'] == user_id and user['password'] == password:
                return user
        return None

USERS = [
    {'id':'a','password':'aaa'},
    {'id':'b','password':'bbb'},
    {'id':'c','password':'ccc'}
]

app = Flask(__name__)
app.secret_key = 'www'
auth_manager = Auth(USERS)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('ログインしてください')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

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
        if not password:
            flash("パスワード入れろやあぁぁ!!!")
            return redirect(url_for('login'))
        
        user = auth_manager.authenticate(user_id, password)

        if user:
            session['user_id'] = user['id']
            return redirect(url_for('myPage'))
        else:
            flash('IDまたはPasswordが異なります')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route("/myPage")
@login_required
def myPage():
    user_id = session.get('user_id')
    return render_template('myPage.html', user_id=user_id)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run('0.0.0.0', 80, debug=True)