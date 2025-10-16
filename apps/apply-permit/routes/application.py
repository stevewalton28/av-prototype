"""Routes for application management."""

from flask import Blueprint, render_template, redirect, url_for, flash, session, request
from storage import ApplicationStore
from datetime import datetime

bp = Blueprint('application', __name__)

@bp.route('/')
def start():
    """Start page for the application."""
    return render_template('start.html')

@bp.route('/dashboard')
def dashboard():
    """User dashboard showing all applications."""
    # Mock data for the dashboard
    revoked_vehicles = [
        {
            'model': 'Model S',
            'variant': 'Plaid',
            'model_year': '2020-2023',
            'revocation_date': '2024-01-15',
            'status': 'Revoked',
            'reason': 'Safety update required for autonomous features',
            'last_updated': '2024-01-15',
            'authorisation_date': '2023-12-01'
        }
    ]

    draft_applications = [
        # Model Y Juniper Variants
        {
            'model': 'Model Y',
            'variant': 'Launch Series AWD',
            'model_year': '2025+ (Juniper)',
            'updated_at': '2024-01-24',
            'last_updated': '2024-01-24',
            'status': 'Draft'
        },
        # Semi Variants
        {
            'model': 'Semi',
            'variant': 'Regular Range',
            'model_year': '2024+',
            'updated_at': '2024-01-05',
            'last_updated': '2024-01-05',
            'status': 'Draft'
        },
        {
            'model': 'Semi',
            'variant': 'Long Range',
            'model_year': '2024+',
            'updated_at': '2024-01-04',
            'last_updated': '2024-01-04',
            'status': 'Draft'
        }
    ]

    assessment_vehicles = [
        # Model Y Juniper Variants
        {
            'model': 'Model Y',
            'variant': 'Long Range AWD',
            'model_year': '2025+ (Juniper)',
            'submission_date': '2024-01-25',
            'last_updated': '2024-01-25',
            'authorisation_date': '2024-01-25',
            'status': 'Under Assessment'
        },
        {
            'model': 'Model Y',
            'variant': 'Performance',
            'model_year': '2025+ (Juniper)',
            'submission_date': '2024-01-24',
            'last_updated': '2024-01-24',
            'authorisation_date': '2024-01-24',
            'status': 'Under Review'
        },
        # Model 3 Highland Variants
        {
            'model': 'Model 3',
            'variant': 'Long Range AWD',
            'model_year': '2024+ (Highland)',
            'submission_date': '2024-01-15',
            'last_updated': '2024-01-15',
            'authorisation_date': '2024-01-15',
            'status': 'Under Assessment'
        },
        {
            'model': 'Model 3',
            'variant': 'Performance',
            'model_year': '2024+ (Highland)',
            'submission_date': '2024-01-14',
            'last_updated': '2024-01-14',
            'authorisation_date': '2024-01-14',
            'status': 'Under Review'
        },
        {
            'model': 'Model 3',
            'variant': 'Rear-Wheel Drive',
            'model_year': '2024+ (Highland)',
            'submission_date': '2024-01-13',
            'last_updated': '2024-01-13',
            'authorisation_date': '2024-01-13',
            'status': 'Under Review'
        }
    ]

    approved_vehicles = [
        # Model S Variants
        {
            'model': 'Model S',
            'variant': 'Long Range',
            'model_year': '2020-2023',
            'approval_date': '2023-12-15',
            'status': 'Full Authorisation'
        },
        {
            'model': 'Model S',
            'variant': 'Dual Motor AWD',
            'model_year': '2020-2023',
            'approval_date': '2023-12-10',
            'status': 'Full Authorisation'
        },
        # Model X Variants
        {
            'model': 'Model X',
            'variant': 'Plaid',
            'model_year': '2021-2023',
            'approval_date': '2023-11-15',
            'status': 'Full Authorisation'
        },
        {
            'model': 'Model X',
            'variant': 'Long Range',
            'model_year': '2021-2023',
            'approval_date': '2023-11-10',
            'status': 'Full Authorisation'
        },
        # Model 3 Pre-Highland Variants
        {
            'model': 'Model 3',
            'variant': 'Performance',
            'model_year': '2017-2023',
            'approval_date': '2023-10-15',
            'status': 'Full Authorisation'
        },
        {
            'model': 'Model 3',
            'variant': 'Long Range AWD',
            'model_year': '2017-2023',
            'approval_date': '2023-10-10',
            'status': 'Provisional Authorisation'
        },
        {
            'model': 'Model 3',
            'variant': 'Rear-Wheel Drive',
            'model_year': '2017-2023',
            'approval_date': '2023-10-05',
            'status': 'Provisional Authorisation'
        },
        # Model Y Pre-Juniper Variants
        {
            'model': 'Model Y',
            'variant': 'Performance',
            'model_year': '2020-2024',
            'approval_date': '2023-09-15',
            'status': 'Full Authorisation'
        },
        {
            'model': 'Model Y',
            'variant': 'Long Range AWD',
            'model_year': '2020-2024',
            'approval_date': '2023-09-10',
            'status': 'Provisional Authorisation'
        },
        {
            'model': 'Model Y',
            'variant': 'Rear-Wheel Drive',
            'model_year': '2020-2024',
            'approval_date': '2023-09-05',
            'status': 'Provisional Authorisation'
        }
    ]
    
    # Set mock session data
    if 'user' not in session:
        session['user'] = {
            'manufacturer': 'Tesla',
            'email': 'permits@tesla.com'
        }
    
    return render_template('dashboard.html', 
                         revoked_vehicles=revoked_vehicles,
                         draft_applications=draft_applications,
                         assessment_vehicles=assessment_vehicles,
                         approved_vehicles=approved_vehicles,
                         sort=request.args.get('sort', 'created_at'),
                         direction=request.args.get('direction', 'desc'))

@bp.route('/new-assessment')
def new_assessment():
    """Start a new assessment."""
    ApplicationStore.create_application(model="")  # Initialize with empty model, will be set in model_details
    return redirect(url_for('assessment.model_details'))

@bp.route('/submit-application', methods=['POST'])
def submit_application():
    """Submit the completed application."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # TODO: Implement proper submission
    ApplicationStore.submit_application()
    flash('Application submitted successfully')
    return redirect(url_for('application.dashboard'))
