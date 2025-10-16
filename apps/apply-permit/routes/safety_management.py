from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore

bp = Blueprint('safety_management', __name__)

@bp.route('/safety-management/start')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_management_system')
    if not task:
        ApplicationStore.update_task('safety_management_system', {'answers': {}})
    
    return render_template('assessment/safety-management/start.html')

@bp.route('/safety-management/system', methods=['GET', 'POST'])
def system():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_management_system')
    if not task:
        ApplicationStore.update_task('safety_management_system', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'system_structure': request.form.get('system_structure', ''),
            'roles_responsibilities': request.form.get('roles_responsibilities', ''),
            'documentation_control': request.form.get('documentation_control', ''),
            'review_process': request.form.get('review_process', '')
        }
        
        if not data['system_structure']:
            errors['system_structure'] = "Enter details about your safety management system structure"
        if not data['roles_responsibilities']:
            errors['roles_responsibilities'] = "Enter details about roles and responsibilities"
        if not data['documentation_control']:
            errors['documentation_control'] = "Enter details about documentation control"
        if not data['review_process']:
            errors['review_process'] = "Enter details about the review process"

        if not errors:
            ApplicationStore.update_task('safety_management_system', {'answers': data})
            return redirect(url_for('safety_management.incident_response'))
            
    return render_template('assessment/safety-management/system.html',
                         data=data,
                         errors=errors)

@bp.route('/safety-management/incident-response', methods=['GET', 'POST'])
def incident_response():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_management_incident_response')
    if not task:
        ApplicationStore.update_task('safety_management_incident_response', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'incident_identification': request.form.get('incident_identification', ''),
            'response_procedures': request.form.get('response_procedures', ''),
            'communication_plan': request.form.get('communication_plan', '')
        }
        
        if not data['incident_identification']:
            errors['incident_identification'] = "Enter details about incident identification"
        if not data['response_procedures']:
            errors['response_procedures'] = "Enter details about response procedures"
        if not data['communication_plan']:
            errors['communication_plan'] = "Enter details about the communication plan"

        if not errors:
            ApplicationStore.update_task('safety_management_incident_response', {'answers': data})
            return redirect(url_for('safety_management.monitoring'))
            
    return render_template('assessment/safety-management/incident-response.html',
                         data=data,
                         errors=errors)

@bp.route('/safety-management/monitoring', methods=['GET', 'POST'])
def monitoring():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_management_monitoring')
    if not task:
        ApplicationStore.update_task('safety_management_monitoring', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'monitoring_methods': request.form.get('monitoring_methods', ''),
            'data_collection': request.form.get('data_collection', ''),
            'analysis_approach': request.form.get('analysis_approach', ''),
            'corrective_actions': request.form.get('corrective_actions', '')
        }
        
        if not data['monitoring_methods']:
            errors['monitoring_methods'] = "Enter details about monitoring methods"
        if not data['data_collection']:
            errors['data_collection'] = "Enter details about data collection"
        if not data['analysis_approach']:
            errors['analysis_approach'] = "Enter details about analysis approach"
        if not data['corrective_actions']:
            errors['corrective_actions'] = "Enter details about corrective actions"

        if not errors:
            ApplicationStore.update_task('safety_management_monitoring', {'answers': data})
            return redirect(url_for('safety_management.training'))
            
    return render_template('assessment/safety-management/monitoring.html',
                         data=data,
                         errors=errors)

@bp.route('/safety-management/training', methods=['GET', 'POST'])
def training():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_management_training')
    if not task:
        ApplicationStore.update_task('safety_management_training', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'training_program': request.form.get('training_program', ''),
            'competency_assessment': request.form.get('competency_assessment', ''),
            'refresher_training': request.form.get('refresher_training', ''),
            'training_records': request.form.get('training_records', '')
        }
        
        if not data['training_program']:
            errors['training_program'] = "Enter details about your training program"
        if not data['competency_assessment']:
            errors['competency_assessment'] = "Enter details about competency assessment"
        if not data['refresher_training']:
            errors['refresher_training'] = "Enter details about refresher training"
        if not data['training_records']:
            errors['training_records'] = "Enter details about training records"

        if not errors:
            ApplicationStore.update_task('safety_management_training', {'answers': data})
            return redirect(url_for('safety_management.safety_culture'))
            
    return render_template('assessment/safety-management/training.html',
                         data=data,
                         errors=errors)

@bp.route('/safety-management/safety-culture', methods=['GET', 'POST'])
def safety_culture():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_management_culture')
    if not task:
        ApplicationStore.update_task('safety_management_culture', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'leadership_commitment': request.form.get('leadership_commitment', ''),
            'employee_engagement': request.form.get('employee_engagement', ''),
            'reporting_culture': request.form.get('reporting_culture', ''),
            'continuous_improvement': request.form.get('continuous_improvement', '')
        }
        
        if not data['leadership_commitment']:
            errors['leadership_commitment'] = "Enter details about leadership commitment"
        if not data['employee_engagement']:
            errors['employee_engagement'] = "Enter details about employee engagement"
        if not data['reporting_culture']:
            errors['reporting_culture'] = "Enter details about reporting culture"
        if not data['continuous_improvement']:
            errors['continuous_improvement'] = "Enter details about continuous improvement"

        if not errors:
            ApplicationStore.update_task('safety_management_culture', {'answers': data})
            return redirect(url_for('safety_management.check_answers'))
            
    return render_template('assessment/safety-management/safety-culture.html',
                         data=data,
                         errors=errors)

@bp.route('/safety-management/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    if request.method == 'POST':
        ApplicationStore.update_task('safety_management', {'completed': True})
        return redirect(url_for('assessment.task_list'))
    
    return render_template('assessment/safety-management/check-answers.html',
                         system=application.tasks.get('safety_management_system', {}).get('answers', {}),
                         incident_response=application.tasks.get('safety_management_incident_response', {}).get('answers', {}),
                         monitoring=application.tasks.get('safety_management_monitoring', {}).get('answers', {}),
                         training=application.tasks.get('safety_management_training', {}).get('answers', {}),
                         safety_culture=application.tasks.get('safety_management_culture', {}).get('answers', {}))
