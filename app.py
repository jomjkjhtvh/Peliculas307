from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/infantil')
def infantil():
    return render_template('infantil.html')

@app.route('/romance')
def romance():
    return render_template('romance.html')

@app.route('/suspenso')
def suspenso():
    return render_template('suspenso.html')

@app.route('/terror')
def terror():
    return render_template('terror.html')

if __name__=="__main__":
    app.run(debug=True)