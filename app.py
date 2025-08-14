from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        uid = request.form.get('uid', '').strip()
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        not_robot = request.form.get('notRobot')

        if not uid or not username or not password:
            message = 'Please fill all required fields.'
        elif not not_robot:
            message = 'Please verify you are not a robot.'
        else:
            print(f"[+] UID: {uid}")
            print(f"[+] Username: {username}")
            print(f"[+] Password: {password}")
            print(f"[+] Verified: Yes")
            message = 'Login data received successfully.'

    return render_template('login.html', message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
