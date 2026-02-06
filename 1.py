from flask import Flask
app=Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello,  world!</p>"
@app.route("/page2")
def page_1():
    return "<p>this is my page</p>"
if __name__=='__main__':
    app.run(debug=True)
