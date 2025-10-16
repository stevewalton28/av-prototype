from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore

bp = Blueprint('operator_safety_management', __name__)

@bp.route('/operator-safety-management/start')
def start():
    return render_template('assessment/operator-safety-management/start.html')

@bp.route('/operator-safety-management/safety-system', methods=['GET', 'POST'])
def safety_system():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_system')
    if not task:
        ApplicationStore.update_task('safety_system', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'system_structure': request.form.get('system_structure', ''),
            'safety_policies': request.form.get('safety_policies', ''),
            'management_commitment': request.form.get('management_commitment', ''),
            'continuous_improvement': request.form.get('continuous_improvement', '')
        }
        
        if not data['system_structure']:
            errors['system_structure'] = "Enter details about your safety management system structure"
        if not data['safety_policies']:
            errors['safety_policies'] = "Enter details about your safety policies"
        if not data['management_commitment']:
            errors['management_commitment'] = "Enter details about management commitment"
        if not data['continuous_improvement']:
            errors['continuous_improvement'] = "Enter details about continuous improvement"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('safety_system', {'answers': answers})
            return redirect(url_for('operator_safety_management.risk_assessment'))
            
    return render_template('assessment/operator-safety-management/safety-system.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/operator-safety-management/risk-assessment', methods=['GET', 'POST'])
def risk_assessment():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('risk_assessment')
    if not task:
        ApplicationStore.update_task('risk_assessment', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'assessment_methodology': request.form.get('assessment_methodology', ''),
            'hazard_identification': request.form.get('hazard_identification', ''),
            'risk_controls': request.form.get('risk_controls', ''),
            'review_process': request.form.get('review_process', '')
        }
        
        if not data['assessment_methodology']:
            errors['assessment_methodology'] = "Enter details about your risk assessment methodology"
        if not data['hazard_identification']:
            errors['hazard_identification'] = "Enter details about hazard identification"
        if not data['risk_controls']:
            errors['risk_controls'] = "Enter details about risk controls"
        if not data['review_process']:
            errors['review_process'] = "Enter details about review process"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('risk_assessment', {'answers': answers})
            return redirect(url_for('operator_safety_management.incident_response'))
            
    return render_template('assessment/operator-safety-management/risk-assessment.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/operator-safety-management/incident-response', methods=['GET', 'POST'])
def incident_response():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('incident_response')
    if not task:
        ApplicationStore.update_task('incident_response', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'response_procedures': request.form.get('response_procedures', ''),
            'investigation_process': request.form.get('investigation_process', ''),
            'corrective_actions': request.form.get('corrective_actions', ''),
            'lessons_learned': request.form.get('lessons_learned', '')
        }
        
        if not data['response_procedures']:
            errors['response_procedures'] = "Enter details about incident response procedures"
        if not data['investigation_process']:
            errors['investigation_process'] = "Enter details about investigation process"
        if not data['corrective_actions']:
            errors['corrective_actions'] = "Enter details about corrective actions"
        if not data['lessons_learned']:
            errors['lessons_learned'] = "Enter details about lessons learned process"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('incident_response', {'answers': answers})
            return redirect(url_for('operator_safety_management.staff_competency'))
            
    return render_template('assessment/operator-safety-management/incident-response.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/operator-safety-management/staff-competency', methods=['GET', 'POST'])
def staff_competency():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('staff_competency')
    if not task:
        ApplicationStore.update_task('staff_competency', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'competency_requirements': request.form.get('competency_requirements', ''),
            'training_program': request.form.get('training_program', ''),
            'assessment_methods': request.form.get('assessment_methods', ''),
            'development_plans': request.form.get('development_plans', '')
        }
        
        if not data['competency_requirements']:
            errors['competency_requirements'] = "Enter details about competency requirements"
        if not data['training_program']:
            errors['training_program'] = "Enter details about training program"
        if not data['assessment_methods']:
            errors['assessment_methods'] = "Enter details about assessment methods"
        if not data['development_plans']:
            errors['development_plans'] = "Enter details about development plans"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('staff_competency', {'answers': answers})
            return redirect(url_for('operator_safety_management.safety_metrics'))
            
    return render_template('assessment/operator-safety-management/staff-competency.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/operator-safety-management/safety-metrics', methods=['GET', 'POST'])
def safety_metrics():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_metrics')
    if not task:
        ApplicationStore.update_task('safety_metrics', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'key_indicators': request.form.get('key_indicators', ''),
            'data_collection': request.form.get('data_collection', ''),
            'analysis_methods': request.form.get('analysis_methods', ''),
            'improvement_actions': request.form.get('improvement_actions', '')
        }
        
        if not data['key_indicators']:
            errors['key_indicators'] = "Enter details about key safety indicators"
        if not data['data_collection']:
            errors['data_collection'] = "Enter details about data collection"
        if not data['analysis_methods']:
            errors['analysis_methods'] = "Enter details about analysis methods"
        if not data['improvement_actions']:
            errors['improvement_actions'] = "Enter details about improvement actions"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('safety_metrics', {'answers': answers})
            return redirect(url_for('operator_safety_management.check_answers'))
            
    return render_template('assessment/operator-safety-management/safety-metrics.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/operator-safety-management/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    if request.method == 'POST':
        ApplicationStore.update_task('operator_safety_management', {'completed': True})
        return redirect(url_for('assessment.task_list'))
    
    return render_template('assessment/operator-safety-management/check-answers.html',
                         safety_system=application.tasks.get('safety_system', {}).get('answers', {}),
                         risk_assessment=application.tasks.get('risk_assessment', {}).get('answers', {}),
                         incident_response=application.tasks.get('incident_response', {}).get('answers', {}),
                         staff_competency=application.tasks.get('staff_competency', {}).get('answers', {}),
                         safety_metrics=application.tasks.get('safety_metrics', {}).get('answers', {}))
