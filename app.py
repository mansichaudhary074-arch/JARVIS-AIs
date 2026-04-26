from flask import Flask, render_template,request, jsonify
import jarvis

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # ✅ unchanged


@app.route('/start')
def start_page():
    return render_template('start.html')  # ✅ new page


# @app.route('/listen')
# def listen():
#     text = jarvis.take_command()
#     return jsonify({"text": text})

@app.route('/process', methods=['POST'])
def process():
    data = request.get_json()
    user_input = data['message']

    print("User said:", user_input)

    # 👇 CALL JARVIS FUNCTION
    result = jarvis.process_command(user_input)

    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)