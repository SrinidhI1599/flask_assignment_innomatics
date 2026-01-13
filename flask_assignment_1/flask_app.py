from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def input_page():
    return render_template('input_file.html')

@app.route("/output_file", methods=['POST'])
def output_page():
    user_input = request.form['user_input']
    user_input = user_input.upper()

    result = "Hello "+ user_input +"!"

    return render_template('output_file.html', result=result)


if __name__ == "__main__":
    app.run(debug=True)