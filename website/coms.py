from . import db
from flask import Blueprint, request, jsonify
from .models import Plate, Log  # adjust import as needed

coms = Blueprint('coms', __name__)

@coms.route('/get_plates', methods=['GET'])
def get_plates():
    plates = Plate.query.all()
    plates_list = []
    for plate in plates:
        plates_list.append({
            'id': plate.id,
            'data': plate.data,
            'date': plate.date.strftime('%Y-%m-%d %H:%M:%S'),
            'user_id': plate.user_id
        })
    return jsonify(plates_list)

@coms.route('/add_log', methods=['POST'])
def add_log():
    data = request.get_json()
    plateId = data.get('plateId')

    if not plateId:
        return jsonify({'error': 'Missing plate'}), 400

    plate_exists = Plate.query.filter_by(id=plateId).first()
    if not plate_exists:
        return jsonify({'error': 'Plate id not found in plates'}), 404

    new_log = Log(plateId=plateId)
    db.session.add(new_log)
    db.session.commit()

    return jsonify({'message': 'Log added successfully', 'plateId': plateId}), 201