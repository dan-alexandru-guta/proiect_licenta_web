from flask import Blueprint, render_template
from flask_login import login_required, current_user
from .models import Log, Plate  # update as needed
from . import db

logs = Blueprint('logs', __name__)

@logs.route('/logs')
@login_required
def logs_page():
    logs = Log.query.order_by(Log.date.desc()).all()  # Newest first
    plates = {plate.id: plate.data for plate in Plate.query.all()}  # map plate_id to plate

    return render_template('logs.html', logs=logs, plates=plates, user=current_user)
