from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def home():

    suggestion = ""

    if request.method == 'POST':
        room = request.form['room']
        style = request.form['style']

        if room == "Living Room" and style == "Modern":
            suggestion = "Use a neutral color sofa, glass coffee table, LED lighting, and wall art."
        
        elif room == "Bedroom" and style == "Luxury":
            suggestion = "Use king-size bed, velvet cushions, chandelier lighting and warm colors."
        
        elif room == "Kitchen" and style == "Minimal":
            suggestion = "Use white cabinets, hidden storage, simple backsplash and soft lighting."
        
        else:
            suggestion = "Try combining room types with styles like Modern, Luxury or Minimal."

    return render_template("index.html", suggestion=suggestion)

if __name__ == "__main__":
    app.run(debug=True)