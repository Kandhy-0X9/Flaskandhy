from flask import Flask, render_template, request
app = Flask(__name__) # turn this file to a flask app
@app.route("/")
def index():
    # # if name in URL
    # if "name" in request.args:
    #     name = request.args["name"] # args is a dict, name is key
    # else:
    #     name = "NAME_PLACEHOLDER"
    # name=request.args.get("name", "Place_Holder") # same as the if statement above
    return render_template('index.html') # placeholder is the value