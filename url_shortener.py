from flask import Flask, request, redirect, jsonify
import random, string



app = Flask(__name__)

url_database ={}

@app.route('/shorten',methods = ['POST'])

def shorten_url():
    long_url = request.get_json()['url']
    letters_and_digits = string.ascii_letters + string.digits
    short_code = ''.join(random.choice(letters_and_digits)  for i in range(6))
    url_database[short_code] = long_url

    return jsonify({'short_link':f'http://127.0.0.1.5000/{short_code}'})

@app.route('/<short_code>')

def redirect_to_url(short_code):
    if short_code in url_database:
        long_url = url_database[short_code]
        
        return redirect(long_url)
    else:
        return "link not found",404


if __name__ == '__main__':
    app.run(debug=True)
