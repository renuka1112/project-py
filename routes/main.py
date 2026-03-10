"""
Main Routes Blueprint - Homepage and general pages
"""

from flask import Blueprint, render_template, session
from flask_login import current_user

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return render_template('index_logged_in.html')
    return render_template('index.html')

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/contact')
def contact():
    return render_template('contact.html')

@main_bp.route('/how-it-works')
def how_it_works():
    return render_template('how_it_works.html')
