"""
Photographer Routes Blueprint
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import current_user, login_required
from models import Photographer, Package, User
from app import db
from datetime import datetime

photographer_bp = Blueprint('photographer', __name__, url_prefix='/photographers')

@photographer_bp.route('/')
def list_photographers():
    page = request.args.get('page', 1, type=int)
    specialization = request.args.get('specialization', '', type=str)
    search = request.args.get('search', '', type=str)
    
    query = Photographer.query
    
    if specialization:
        query = query.filter_by(specialization=specialization)
    
    if search:
        query = query.join(User).filter(
            (User.first_name.ilike(f'%{search}%')) |
            (User.last_name.ilike(f'%{search}%')) |
            (Photographer.bio.ilike(f'%{search}%'))
        )
    
    photographers = query.paginate(page=page, per_page=12)
    
    specializations = [
        'Wedding', 'Portrait', 'Events', 'Corporate',
        'Fashion', 'Sports', 'Landscape', 'Other'
    ]
    
    return render_template(
        'photographer/list.html',
        photographers=photographers,
        specializations=specializations,
        current_specialization=specialization,
        search_query=search
    )

@photographer_bp.route('/<int:photographer_id>')
def view_photographer(photographer_id):
    photographer = Photographer.query.get_or_404(photographer_id)
    packages = Package.query.filter_by(photographer_id=photographer_id).all()
    
    return render_template(
        'photographer/detail.html',
        photographer=photographer,
        packages=packages
    )

@photographer_bp.route('/setup', methods=['GET', 'POST'])
@login_required
def setup_profile():
    if not current_user.is_photographer:
        flash('Only photographers can access this page.', 'danger')
        return redirect(url_for('main.index'))
    
    photographer = Photographer.query.filter_by(user_id=current_user.id).first()
    
    if request.method == 'POST':
        if not photographer:
            photographer = Photographer(user_id=current_user.id)
        
        photographer.bio = request.form.get('bio')
        photographer.specialization = request.form.get('specialization')
        photographer.hourly_rate = float(request.form.get('hourly_rate', 0))
        photographer.years_experience = int(request.form.get('years_experience', 0))
        photographer.portfolio_url = request.form.get('portfolio_url')
        photographer.availability = request.form.get('availability')
        
        db.session.add(photographer)
        db.session.commit()
        
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('photographer.view_photographer', photographer_id=photographer.id))
    
    return render_template('photographer/setup_profile.html', photographer=photographer)

@photographer_bp.route('/<int:photographer_id>/packages', methods=['GET', 'POST'])
@login_required
def manage_packages(photographer_id):
    photographer = Photographer.query.get_or_404(photographer_id)
    
    # Check authorization
    if photographer.user_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        price = float(request.form.get('price', 0))
        duration_hours = int(request.form.get('duration_hours', 1))
        included_photos = int(request.form.get('included_photos', 0))
        includes_editing = request.form.get('includes_editing') == 'on'
        
        package = Package(
            photographer_id=photographer_id,
            name=name,
            description=description,
            price=price,
            duration_hours=duration_hours,
            included_photos=included_photos,
            includes_editing=includes_editing
        )
        
        db.session.add(package)
        db.session.commit()
        
        flash('Package created successfully!', 'success')
        return redirect(url_for('photographer.manage_packages', photographer_id=photographer_id))
    
    packages = Package.query.filter_by(photographer_id=photographer_id).all()
    return render_template('photographer/manage_packages.html', photographer=photographer, packages=packages)
