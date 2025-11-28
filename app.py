
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

 
users = {}

OTP_CODE = "999" 

@app.route('/')
def home():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')

    if username in users:
        return "Username already exists. Please enter another name."
    else:
        users[username] = password
        
        return redirect(url_for('login_page'))

@app.route('/login')
def login_page():
    return render_template('login.html')


@app.route('/verify', methods=['POST'])
def verify():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if username in users and users[username] == password:
        
        return render_template('verify.html', name=username)
    else:
        return "Invalid username or password"


@app.route('/success', methods=['POST'])
def success_page():
    

    otp = request.form.get('otp')
    username = request.form.get('username')
    
    
    if not otp or not username:
        return "Error: Required OTP or username data is missing.", 400


    if otp == OTP_CODE: 
        
        return render_template('success.html', name=username)
    else:
        
        return "Invalid OTP. ACCESS DENIED", 401

if __name__ == '__main__':
    app.run(debug=True)