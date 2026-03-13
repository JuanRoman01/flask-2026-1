from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def mainRuta():
        return "<marquee>A cuanto los helao de a 10</marquee>";

@app.route("/hola")
def hola():
        return "<H1>Hola we</H1>";

@app.route("/hello/")
@app.route("/hello/<name>")
def hello(name = None):
    return render_template('hello.html', person = name)
