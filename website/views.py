from flask import Blueprint, render_template, request, flash, jsonify, redirect, url_for, abort
from flask_login import login_required, current_user
from .models import Plate
from . import db
import json

views = Blueprint('views', __name__)


@views.route('/', methods=['GET', 'POST'])
@login_required
def home():
    if request.method == 'POST':
        plate = request.form.get('plate').strip().upper()

        if len(plate) < 1:
            flash('Plate is too short!', category='error')
        elif Plate.query.filter_by(data=plate).first():
            flash('Plate already exists in the system!', category='error')
        else:
            new_plate = Plate(data=plate, user_id=current_user.id)
            db.session.add(new_plate)
            db.session.commit()
            flash('Plate added!', category='success')

    return render_template("home.html", user=current_user)


@views.route('/edit-plate/<int:plate_id>', methods=['GET', 'POST'])
@login_required
def edit_plate_user(plate_id):
    plate = Plate.query.get_or_404(plate_id)

    if plate.user_id != current_user.id:
        abort(403)

    if request.method == 'POST':
        new_data = request.form.get('plate').strip().upper()

        if len(new_data) < 1:
            flash('Plate is too short!', category='error')
        elif Plate.query.filter(Plate.data == new_data, Plate.id != plate.id).first():
            flash('Plate already exists in the system!', category='error')
        else:
            plate.data = new_data
            db.session.commit()
            flash('Plate updated!', category='success')
            return redirect(url_for('views.home'))

    return render_template("user_edit_plate.html", plate=plate, user=current_user)


@views.route('/delete-plate', methods=['POST'])
@login_required
def delete_plate():
    plate = json.loads(request.data)  # expects JSON from JS
    plate_id = plate.get('plateId')
    plate = Plate.query.get(plate_id)

    if plate:
        if plate.user_id == current_user.id or getattr(current_user, 'type', '') == 'admin':
            db.session.delete(plate)
            db.session.commit()

    return jsonify({})
