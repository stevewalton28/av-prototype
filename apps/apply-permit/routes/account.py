"""Routes for account management."""

from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint('account', __name__)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login."""
    if request.method == 'POST':
        # Just redirect to dashboard - this is a prototype
        return redirect(url_for('application.dashboard'))
    return render_template('account/login.html')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration."""
    if request.method == 'POST':
        # Just redirect to dashboard - this is a prototype
        return redirect(url_for('application.dashboard'))
    return render_template('account/register.html')

@bp.route('/logout')
def logout():
    """Handle user logout."""
    session.clear()
    return redirect(url_for('account.login'))
