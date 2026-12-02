import re
from random import randint

from flask import jsonify


MAX_NOTATION_LENGTH = 512
MAX_ROLLS = 1000
MAX_SIDES = 1_000_000
MAX_REQUEST_BYTES = 4096
DICE_GROUP = re.compile(r'([0-9]+)d([0-9]+)')


def roll_notation(notation):
    if not isinstance(notation, str) or not 0 < len(notation) <= MAX_NOTATION_LENGTH:
        return jsonify(error='Invalid dice notation'), 400

    groups = []
    total = 0
    for group in notation.split(','):
        match = DICE_GROUP.fullmatch(group)
        if not match:
            return jsonify(error='Invalid dice notation'), 400
        count_text, sides_text = match.groups()
        count = int(count_text)
        sides = int(sides_text)
        total += count
        if total > MAX_ROLLS or not 1 <= sides <= MAX_SIDES:
            return jsonify(error='Roll count or dice size exceeds the limit'), 400
        groups.append((sides_text, count, sides))

    response = {
        sides_text: [randint(1, sides) for _ in range(count)]
        for sides_text, count, sides in groups
    }
    response['sum'] = sum(sum(values) for values in response.values())
    return jsonify(response)


def roll_dice(request):
    notation = request.args.get('dice_string')
    if notation is None:
        request.max_content_length = MAX_REQUEST_BYTES
        body = request.get_json(silent=True)
        notation = body.get('dice_string') if isinstance(body, dict) else None
    return roll_notation(notation)
