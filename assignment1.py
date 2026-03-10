# Hi go to GitHub and create a project  flask2-python
# Clone the project 
# Create  three web pages
# One displaying the list of cities in England 
# Another displaying four cooking utensils  with total prices
# Another a page a displaying 5 courses offered in the University 

from flask import Flask
app = Flask (__name__)


@ app.route("/")
def home():
    return "<h2>Welcome to Cloud computing</h2>"

@ app.route("/dir")
def dir():
    city1 = "London"
    city2 = "Cardiff"
    city3 = "Sheffield"
    city4 = "Brighton"
    collect = "The list of cities in England: " + str(city1) + " ," + str(city2) +  " ," + str(city3) +  " ," + str(city4)
    return collect

@ app.route("/cooking")
def cooking():
    items = "spoon","pot","fork","knives"
    spoon = 100
    pot = 50
    fork = 20
    knives = 50
    total = spoon+pot+fork+knives
    collect = "These are the cooking utensils: " + str(items) + "Items total price " + str(total)
    return collect

@ app.route("/course")
def course():
    subject1 = "English"
    subject2 = "Mathematics"
    subject3 = "Biology"
    subject4 = "Chemistry"
    subject5 = "Physics"
    collect = "These are the 5 courses offered in the University: " + str(subject1) + ",  " + str(subject2) + ", " + str(subject3) + " , " + str(subject4) + " , " + str(subject5)
    return collect


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5004, debug=True)

