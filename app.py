from flask import Flask, render_template,request

app = Flask(__name__)


# decorator
@app.route('/')
def index():
    return render_template('index.html')

#ROutes and URls (only handle get request)
@app.route('/hello', methods= ['GET','POST'])
def hello():
    return "Hello World"

@app.route('/greet/<name>')
def greet(name):
    return f"Hello {name}"


#both {GET } and {POST} request

@app.route('/Zia', methods = ['GET', 'POST'])
def Zia():
    if request.method == 'GET':
        return 'You made a GET request\n'
    elif request.method == 'POST':
        return 'you made a post request\n'
    else:
        return 'YOu will never see this message\n'


if __name__ == '__main__':
    app.run(debug=True)
