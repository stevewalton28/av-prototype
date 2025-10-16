from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore

bp = Blueprint('operational_procedures', __name__)

@bp.route('/assessment/operational-procedures')
def operational_procedures_start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    return render_template('assessment/operational-procedures/operational-procedures.html')

@bp.route('/assessment/operational-procedures/start')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    # Redirect to the first page in the flow
    return redirect(url_for('operational_procedures.control_center'))

@bp.route('/assessment/operational-procedures/control-center', methods=['GET', 'POST'])
def control_center():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('control_center', {})
    errors = {}

    if request.method == 'POST':
        facility_layout = request.form.get('facility_layout')
        equipment_setup = request.form.get('equipment_setup')
        staffing_arrangements = request.form.get('staffing_arrangements')

        if not facility_layout:
            errors['facility_layout'] = "Enter details about your facility layout"
        if not equipment_setup:
            errors['equipment_setup'] = "Enter details about your equipment setup"
        if not staffing_arrangements:
            errors['staffing_arrangements'] = "Enter details about your staffing arrangements"

        if not errors:
            answers = task.get('answers', {})
            answers['control_center'] = {
                'facility_layout': facility_layout,
                'equipment_setup': equipment_setup,
                'staffing_arrangements': staffing_arrangements
            }
            ApplicationStore.update_task('operational_procedures', {'answers': answers})
            return redirect(url_for('operational_procedures.monitoring'))

    return render_template('assessment/operational-procedures/control-center.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/operational-procedures/monitoring', methods=['GET', 'POST'])
def monitoring():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('monitoring', {})
    errors = {}
    
    if request.method == 'POST':
        monitoring_systems = request.form.get('monitoring_systems')
        data_collection = request.form.get('data_collection')
        performance_metrics = request.form.get('performance_metrics')
        reporting_procedures = request.form.get('reporting_procedures')
        
        if not monitoring_systems:
            errors['monitoring_systems'] = "Enter details about your monitoring systems"
        if not data_collection:
            errors['data_collection'] = "Enter details about data collection"
        if not performance_metrics:
            errors['performance_metrics'] = "Enter details about performance metrics"
        if not reporting_procedures:
            errors['reporting_procedures'] = "Enter details about reporting procedures"

        if not errors:
            answers = task.get('answers', {})
            answers['monitoring'] = {
                'monitoring_systems': monitoring_systems,
                'data_collection': data_collection,
                'performance_metrics': performance_metrics,
                'reporting_procedures': reporting_procedures
            }
            ApplicationStore.update_task('operational_procedures', {'answers': answers})
            return redirect(url_for('operational_procedures.emergency_protocols'))
            
    return render_template('assessment/operational-procedures/monitoring.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/operational-procedures/emergency-protocols', methods=['GET', 'POST'])
def emergency_protocols():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('emergency_protocols', {})
    errors = {}
    
    if request.method == 'POST':
        emergency_types = request.form.get('emergency_types')
        response_procedures = request.form.get('response_procedures')
        communication_plans = request.form.get('communication_plans')
        recovery_processes = request.form.get('recovery_processes')
        
        if not emergency_types:
            errors['emergency_types'] = "Enter details about emergency types"
        if not response_procedures:
            errors['response_procedures'] = "Enter details about response procedures"
        if not communication_plans:
            errors['communication_plans'] = "Enter details about communication plans"
        if not recovery_processes:
            errors['recovery_processes'] = "Enter details about recovery processes"

        if not errors:
            answers = task.get('answers', {})
            answers['emergency_protocols'] = {
                'emergency_types': emergency_types,
                'response_procedures': response_procedures,
                'communication_plans': communication_plans,
                'recovery_processes': recovery_processes
            }
            ApplicationStore.update_task('operational_procedures', {'answers': answers})
            return redirect(url_for('operational_procedures.staff_training'))
            
    return render_template('assessment/operational-procedures/emergency-protocols.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/operational-procedures/staff-training', methods=['GET', 'POST'])
def staff_training():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('staff_training', {})
    errors = {}
    
    if request.method == 'POST':
        training_curriculum = request.form.get('training_curriculum')
        assessment_methods = request.form.get('assessment_methods')
        certification_process = request.form.get('certification_process')
        ongoing_development = request.form.get('ongoing_development')
        
        if not training_curriculum:
            errors['training_curriculum'] = "Enter details about your training curriculum"
        if not assessment_methods:
            errors['assessment_methods'] = "Enter details about your assessment methods"
        if not certification_process:
            errors['certification_process'] = "Enter details about your certification process"
        if not ongoing_development:
            errors['ongoing_development'] = "Enter details about ongoing development"

        if not errors:
            answers = task.get('answers', {})
            answers['staff_training'] = {
                'training_curriculum': training_curriculum,
                'assessment_methods': assessment_methods,
                'certification_process': certification_process,
                'ongoing_development': ongoing_development
            }
            ApplicationStore.update_task('operational_procedures', {'answers': answers})
            return redirect(url_for('operational_procedures.maintenance'))
            
    return render_template('assessment/operational-procedures/staff-training.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/operational-procedures/maintenance', methods=['GET', 'POST'])
def maintenance():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('maintenance', {})
    errors = {}
    
    if request.method == 'POST':
        maintenance_schedule = request.form.get('maintenance_schedule')
        inspection_procedures = request.form.get('inspection_procedures')
        repair_protocols = request.form.get('repair_protocols')
        documentation_requirements = request.form.get('documentation_requirements')
        
        if not maintenance_schedule:
            errors['maintenance_schedule'] = "Enter details about your maintenance schedule"
        if not inspection_procedures:
            errors['inspection_procedures'] = "Enter details about your inspection procedures"
        if not repair_protocols:
            errors['repair_protocols'] = "Enter details about your repair protocols"
        if not documentation_requirements:
            errors['documentation_requirements'] = "Enter details about your documentation requirements"

        if not errors:
            answers = task.get('answers', {})
            answers['maintenance'] = {
                'maintenance_schedule': maintenance_schedule,
                'inspection_procedures': inspection_procedures,
                'repair_protocols': repair_protocols,
                'documentation_requirements': documentation_requirements
            }
            ApplicationStore.update_task('operational_procedures', {'answers': answers})
            return redirect(url_for('operational_procedures.check_answers'))
            
    return render_template('assessment/operational-procedures/maintenance.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/operational-procedures/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('operational_procedures')
    if not task:
        ApplicationStore.update_task('operational_procedures', {'answers': {}})
        task = {'answers': {}}

    if request.method == 'POST':
        # Mark the task as completed
        ApplicationStore.update_task('operational_procedures', {'completed': True})
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/operational-procedures/check-answers.html',
                         control_center=task.get('answers', {}).get('control_center', {}),
                         monitoring=task.get('answers', {}).get('monitoring', {}),
                         emergency_protocols=task.get('answers', {}).get('emergency_protocols', {}),
                         staff_training=task.get('answers', {}).get('staff_training', {}),
                         maintenance=task.get('answers', {}).get('maintenance', {}))
