"""Routes for assessment management."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from storage import ApplicationStore

bp = Blueprint('assessment', __name__)

@bp.route('/task-list')
def task_list():
    """Task list showing all sections of the application."""
    current_application = ApplicationStore.get_current_application()
    if not current_application:
        return redirect(url_for('application.start'))
    
    return render_template('assessment/task_list.html', 
                         current_application=current_application,
                         application_status=current_application.status,
                         model_name=current_application.model,
                         model_year=current_application.model_year,
                         vehicle_type=current_application.vehicle_type,
                         automation_level=current_application.automation_level,
                         variants=current_application.variants)

@bp.route('/model-details', methods=['GET', 'POST'])
def model_details():
    """Handle vehicle model details."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    errors = {}
    data = {}
    
    if request.method == 'POST':
        model_name = request.form.get('model_name', '').strip()
        model_year = request.form.get('model_year', '').strip()
        variants = request.form.getlist('variants')  
        automation_level = request.form.get('automation_level', '').strip()
        vehicle_type = request.form.get('vehicle_type', '').strip()
        
        # Validate inputs
        if not model_name:
            errors['model_name'] = 'Enter a vehicle model name'
        
        if not model_year:
            errors['model_year'] = 'Enter the model year(s)'
        elif not (model_year.endswith('+') or '-' in model_year):
            errors['model_year'] = 'Enter a valid model year range (e.g., "2020-2023" or "2024+")'
            
        if not variants:
            errors['variants'] = 'Add at least one vehicle variant'
            
        if not automation_level:
            errors['automation_level'] = 'Select an automation level'
            
        if not vehicle_type:
            errors['vehicle_type'] = 'Select a vehicle type'
            
        # If no errors, update the application
        if not errors:
            ApplicationStore.update_model_details({
                'model_name': model_name,
                'model_year': model_year,
                'variants': variants,
                'automation_level': automation_level,
                'vehicle_type': vehicle_type
            })
            return redirect(url_for('assessment.task_list'))
            
        # If there are errors, preserve the form data
        data = {
            'model_name': model_name,
            'model_year': model_year,
            'variants': variants,
            'automation_level': automation_level,
            'vehicle_type': vehicle_type
        }
    
    return render_template('assessment/model-details/model_details.html', 
                         application=application,
                         errors=errors,
                         data=data)
