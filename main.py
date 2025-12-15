from flask import Flask,request, render_template, make_response


app = Flask(__name__)


@app.route('/')
def index():
   mylist = [10, 20 , 30 , 40 , 50]
   return render_template('index.html',mylist= mylist)
@app.route('/')
def base():
    return render_template('base.html')
    

if __name__ == '__main__':
    app.run(debug=True)