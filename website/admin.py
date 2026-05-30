from flask import Blueprint, render_template, request, redirect, url_for, abort
from flask_login import login_required, current_user
from functools import wraps
from datetime import datetime
from . import db  # Replace with your actual import
from .models import User, Plate  # Replace with your actual models

admin = Blueprint('admin', __name__)

# Admin-only decorator
def admin_required(f):
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if getattr(current_user, 'type', None) != 'admin':
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

@admin.route('/admin')
@admin_required
def admin_page():
    users = User.query.all()
    plates = Plate.query.all()
    return render_template('admin.html', users=users, plates=plates, user=current_user)

@admin.route('/admin/edit/user/<int:user_id>', methods=['GET', 'POST'])
@admin_required
def edit_user(user_id):
    user_record = User.query.get_or_404(user_id)
    if request.method == 'POST':
        user_record.email = request.form['email']
        user_record.name = request.form['name']
        user_record.type = request.form['type']
        db.session.commit()
        return redirect(url_for('admin.admin_page'))
    return render_template('edit_user.html', user_record=user_record, user=current_user)

@admin.route('/admin/edit/plate/<int:plate_id>', methods=['GET', 'POST'])
@admin_required
def edit_plate(plate_id):
    plate = Plate.query.get_or_404(plate_id)
    if request.method == 'POST':
        plate.user_id = request.form['user_id']
        plate.data = request.form['data']
        plate.date = datetime.strptime(request.form['date'], '%Y-%m-%d %H:%M:%S')
        db.session.commit()
        return redirect(url_for('admin.admin_page'))
    return render_template('edit_plate.html', plate=plate, user=current_user)

@admin.route('/admin/delete/user/<int:user_id>', methods=['POST'])
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('admin.admin_page'))

@admin.route('/admin/delete/plate/<int:plate_id>', methods=['POST'])
@admin_required
def delete_plate(plate_id):
    plate = Plate.query.get_or_404(plate_id)
    db.session.delete(plate)
    db.session.commit()
    return redirect(url_for('admin.admin_page'))
