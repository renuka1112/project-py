"""
Booking Routes Blueprint
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user, login_required
from models import Booking, Photographer, Package, User
from app import db
from datetime import datetime

booking_bp = Blueprint('booking', __name__, url_prefix='/bookings')

@booking_bp.route('/new/<int:photographer_id>', methods=['GET', 'POST'])
@login_required
def create_booking(photographer_id):
    if current_user.is_photographer:
        flash('Photographers cannot create bookings.', 'warning')
        return redirect(url_for('main.index'))
    
    photographer = Photographer.query.get_or_404(photographer_id)
    packages = Package.query.filter_by(photographer_id=photographer_id).all()
    
    if request.method == 'POST':
        package_id = request.form.get('package_id', type=int)
        event_type = request.form.get('event_type')
        event_date_str = request.form.get('event_date')
        event_location = request.form.get('event_location')
        event_description = request.form.get('event_description')
        notes = request.form.get('notes')
        
        # Validation
        if not all([package_id, event_type, event_date_str, event_location]):
            flash('All required fields must be filled.', 'danger')
            return redirect(url_for('booking.create_booking', photographer_id=photographer_id))
        
        try:
            event_date = datetime.fromisoformat(event_date_str)
            if event_date < datetime.now():
                flash('Event date must be in the future.', 'danger')
                return redirect(url_for('booking.create_booking', photographer_id=photographer_id))
        except ValueError:
            flash('Invalid event date format.', 'danger')
            return redirect(url_for('booking.create_booking', photographer_id=photographer_id))
        
        package = Package.query.get_or_404(package_id)
        
        booking = Booking(
            client_id=current_user.id,
            photographer_id=photographer_id,
            package_id=package_id,
            event_type=event_type,
            event_date=event_date,
            event_location=event_location,
            event_description=event_description,
            total_price=package.price,
            notes=notes,
            status='pending'
        )
        
        db.session.add(booking)
        db.session.commit()
        
        flash('Booking request submitted successfully!', 'success')
        return redirect(url_for('booking.view_booking', booking_id=booking.id))
    
    return render_template('booking/create.html', photographer=photographer, packages=packages)

@booking_bp.route('/<int:booking_id>')
@login_required
def view_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    # Authorization check
    if booking.client_id != current_user.id and booking.photographer_id != current_user.id:
        if not current_user.is_authenticated:
            return redirect(url_for('auth.login'))
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('main.index'))
    
    return render_template('booking/detail.html', booking=booking)

@booking_bp.route('/<int:booking_id>/confirm', methods=['POST'])
@login_required
def confirm_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    # Only photographer can confirm
    if booking.photographer_id != current_user.id:
        flash('Only the photographer can confirm the booking.', 'danger')
        return redirect(url_for('main.index'))
    
    booking.status = 'confirmed'
    db.session.commit()
    
    flash('Booking confirmed!', 'success')
    return redirect(url_for('booking.view_booking', booking_id=booking_id))

@booking_bp.route('/<int:booking_id>/cancel', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    # Authorization check
    if booking.client_id != current_user.id and booking.photographer_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('main.index'))
    
    if booking.status == 'cancelled':
        flash('Booking is already cancelled.', 'warning')
        return redirect(url_for('booking.view_booking', booking_id=booking_id))
    
    if booking.is_past:
        flash('Cannot cancel past bookings.', 'danger')
        return redirect(url_for('booking.view_booking', booking_id=booking_id))
    
    booking.status = 'cancelled'
    db.session.commit()
    
    flash('Booking cancelled.', 'info')
    return redirect(url_for('booking.view_booking', booking_id=booking_id))

@booking_bp.route('/my-bookings')
@login_required
def my_bookings():
    if current_user.is_photographer:
        # Show bookings for this photographer
        photographer = Photographer.query.filter_by(user_id=current_user.id).first()
        if photographer:
            bookings = Booking.query.filter_by(photographer_id=photographer.id).all()
        else:
            bookings = []
    else:
        # Show bookings made by this client
        bookings = Booking.query.filter_by(client_id=current_user.id).all()
    
    upcoming = [b for b in bookings if b.is_upcoming]
    past = [b for b in bookings if b.is_past]
    
    return render_template('booking/my_bookings.html', upcoming=upcoming, past=past)
