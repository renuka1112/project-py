"""
Dashboard Routes Blueprint
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user, login_required
from models import User, Photographer, Booking, Package
from app import db

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@dashboard_bp.route('/')
@login_required
def index():
    if current_user.is_photographer:
        return redirect(url_for('dashboard.photographer_dashboard'))
    else:
        return redirect(url_for('dashboard.client_dashboard'))

@dashboard_bp.route('/client')
@login_required
def client_dashboard():
    if current_user.is_photographer:
        flash('This is a client dashboard.', 'warning')
        return redirect(url_for('dashboard.photographer_dashboard'))
    
    # Get client bookings
    upcoming_bookings = Booking.query.filter_by(client_id=current_user.id).filter(
        Booking.status != 'cancelled'
    ).all()
    upcoming_bookings = [b for b in upcoming_bookings if b.is_upcoming]
    
    completed_bookings = Booking.query.filter_by(client_id=current_user.id).filter(
        Booking.status == 'completed'
    ).all()
    
    stats = {
        'total_bookings': Booking.query.filter_by(client_id=current_user.id).count(),
        'upcoming_bookings': len(upcoming_bookings),
        'completed_bookings': len(completed_bookings),
        'total_spent': sum(b.total_price for b in Booking.query.filter_by(client_id=current_user.id).all())
    }
    
    return render_template('dashboard/client.html', 
                         upcoming_bookings=upcoming_bookings[:5],
                         stats=stats)

@dashboard_bp.route('/photographer')
@login_required
def photographer_dashboard():
    if not current_user.is_photographer:
        flash('This is a photographer dashboard.', 'warning')
        return redirect(url_for('dashboard.client_dashboard'))
    
    photographer = Photographer.query.filter_by(user_id=current_user.id).first()
    if not photographer:
        flash('Please complete your photographer profile first.', 'warning')
        return redirect(url_for('photographer.setup_profile'))
    
    # Get photographer bookings
    bookings = Booking.query.filter_by(photographer_id=photographer.id).all()
    pending_bookings = [b for b in bookings if b.status == 'pending']
    confirmed_bookings = [b for b in bookings if b.status == 'confirmed' and b.is_upcoming]
    completed_bookings = [b for b in bookings if b.status == 'completed']
    
    packages = Package.query.filter_by(photographer_id=photographer.id).all()
    
    stats = {
        'total_bookings': len(bookings),
        'pending_bookings': len(pending_bookings),
        'confirmed_bookings': len(confirmed_bookings),
        'completed_bookings': len(completed_bookings),
        'total_packages': len(packages),
        'average_rating': photographer.rating,
        'total_revenue': sum(b.total_price for b in completed_bookings)
    }
    
    return render_template('dashboard/photographer.html',
                         photographer=photographer,
                         pending_bookings=pending_bookings[:5],
                         confirmed_bookings=confirmed_bookings[:5],
                         stats=stats)

@dashboard_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    if request.method == 'POST':
        current_user.first_name = request.form.get('first_name', current_user.first_name)
        current_user.last_name = request.form.get('last_name', current_user.last_name)
        current_user.phone = request.form.get('phone', current_user.phone)
        
        db.session.commit()
        flash('Settings updated successfully!', 'success')
        return redirect(url_for('dashboard.settings'))
    
    return render_template('dashboard/settings.html')
