from flask import Flask

from dice_func import roll_notation

app = Flask(__name__)


@app.route('/roll/<input>')
def roll_dice(input):
    return roll_notation(input)


if __name__ == '__main__':
    app.run()
