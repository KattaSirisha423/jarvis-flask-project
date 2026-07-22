from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

users = {
    'admin@example.com': {'password': 'adminpass', 'role': 'admin', 'name': 'Admin User'},
    'user@example.com': {'password': 'userpass', 'role': 'user', 'name': 'Normal User'}
}

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login_post():
    email = request.form['email']
    password = request.form['password']
    user = users.get(email)
    if user and user['password'] == password:
        if user['role'] == 'admin':
            return redirect(url_for('admin_dashboard'))
        else:
            return redirect(url_for('user_dashboard'))
    flash('Invalid credentials')
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')

    name = request.form['name']
    email = request.form['email']
    password = request.form['password']
    password_re = request.form['password_re']

    if password != password_re:
        flash('Passwords do not match')
        return redirect(url_for('register'))

    if email in users:
        flash('Email already registered')
        return redirect(url_for('register'))

    users[email] = {'password': password, 'role': 'user', 'name': name}
    flash('Registration successful! Please login.')
    return redirect(url_for('login'))

@app.route('/user-dashboard')
def user_dashboard():
    return render_template('user_dashboard.html')

@app.route('/admin-dashboard')
def admin_dashboard():
    return render_template('admin_dashboard.html')

@app.route('/help')
def help():
    return render_template('help.html')

@app.route('/forgot-password')
def forgot_password():
    return render_template('forgot_password.html')

if __name__ == '__main__':
    app.run(debug=True)
