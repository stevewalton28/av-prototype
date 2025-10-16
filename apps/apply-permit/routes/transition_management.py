from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore

bp = Blueprint('transition_management', __name__)

@bp.route('/transition-management/start')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    task = tasks.get('transition_management_demand_protocols')
    if not task:
        ApplicationStore.update_task('transition_management_demand_protocols', {'answers': {}})
    
    return render_template('assessment/transition-management/start.html')

@bp.route('/transition-management/demand-protocols', methods=['GET', 'POST'])
def demand_protocols():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    task = tasks.get('transition_management_demand_protocols')
    if not task:
        ApplicationStore.update_task('transition_management_demand_protocols', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'trigger_conditions': request.form.get('trigger_conditions', ''),
            'notification_methods': request.form.get('notification_methods', ''),
            'time_allocation': request.form.get('time_allocation', ''),
            'escalation_procedures': request.form.get('escalation_procedures', '')
        }
        
        if not data['trigger_conditions']:
            errors['trigger_conditions'] = "Enter details about transition demand trigger conditions"
        if not data['notification_methods']:
            errors['notification_methods'] = "Enter details about notification methods"
        if not data['time_allocation']:
            errors['time_allocation'] = "Enter details about time allocation"
        if not data['escalation_procedures']:
            errors['escalation_procedures'] = "Enter details about escalation procedures"

        if not errors:
            ApplicationStore.update_task('transition_management_demand_protocols', {'answers': data})
            return redirect(url_for('transition_management.user_interface'))
            
    return render_template('assessment/transition-management/demand-protocols.html',
                         data=data,
                         errors=errors)

@bp.route('/transition-management/user-interface', methods=['GET', 'POST'])
def user_interface():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    task = tasks.get('transition_management_user_interface')
    if not task:
        ApplicationStore.update_task('transition_management_user_interface', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'visual_elements': request.form.get('visual_elements', ''),
            'auditory_cues': request.form.get('auditory_cues', ''),
            'haptic_feedback': request.form.get('haptic_feedback', ''),
            'information_hierarchy': request.form.get('information_hierarchy', '')
        }
        
        if not data['visual_elements']:
            errors['visual_elements'] = "Enter details about visual interface elements"
        if not data['auditory_cues']:
            errors['auditory_cues'] = "Enter details about auditory cues"
        if not data['haptic_feedback']:
            errors['haptic_feedback'] = "Enter details about haptic feedback"
        if not data['information_hierarchy']:
            errors['information_hierarchy'] = "Enter details about information hierarchy"

        if not errors:
            ApplicationStore.update_task('transition_management_user_interface', {'answers': data})
            return redirect(url_for('transition_management.human_factors'))
            
    return render_template('assessment/transition-management/user-interface.html',
                         data=data,
                         errors=errors)

@bp.route('/transition-management/human-factors', methods=['GET', 'POST'])
def human_factors():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    task = tasks.get('transition_management_human_factors')
    if not task:
        ApplicationStore.update_task('transition_management_human_factors', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'cognitive_load': request.form.get('cognitive_load', ''),
            'situational_awareness': request.form.get('situational_awareness', ''),
            'user_experience': request.form.get('user_experience', ''),
            'ergonomic_considerations': request.form.get('ergonomic_considerations', '')
        }
        
        if not data['cognitive_load']:
            errors['cognitive_load'] = "Enter details about cognitive load assessment"
        if not data['situational_awareness']:
            errors['situational_awareness'] = "Enter details about situational awareness"
        if not data['user_experience']:
            errors['user_experience'] = "Enter details about user experience"
        if not data['ergonomic_considerations']:
            errors['ergonomic_considerations'] = "Enter details about ergonomic considerations"

        if not errors:
            ApplicationStore.update_task('transition_management_human_factors', {'answers': data})
            return redirect(url_for('transition_management.response_time'))
            
    return render_template('assessment/transition-management/human-factors.html',
                         data=data,
                         errors=errors)

@bp.route('/transition-management/response-time', methods=['GET', 'POST'])
def response_time():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    task = tasks.get('transition_management_response_time')
    if not task:
        ApplicationStore.update_task('transition_management_response_time', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'measurement_methods': request.form.get('measurement_methods', ''),
            'baseline_data': request.form.get('baseline_data', ''),
            'environmental_factors': request.form.get('environmental_factors', ''),
            'performance_metrics': request.form.get('performance_metrics', '')
        }
        
        if not data['measurement_methods']:
            errors['measurement_methods'] = "Enter details about response time measurement methods"
        if not data['baseline_data']:
            errors['baseline_data'] = "Enter details about baseline response time data"
        if not data['environmental_factors']:
            errors['environmental_factors'] = "Enter details about environmental factors"
        if not data['performance_metrics']:
            errors['performance_metrics'] = "Enter details about performance metrics"

        if not errors:
            ApplicationStore.update_task('transition_management_response_time', {'answers': data})
            return redirect(url_for('transition_management.fallback_scenarios'))
            
    return render_template('assessment/transition-management/response-time.html',
                         data=data,
                         errors=errors)

@bp.route('/transition-management/fallback-scenarios', methods=['GET', 'POST'])
def fallback_scenarios():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    task = tasks.get('transition_management_fallback_scenarios')
    if not task:
        ApplicationStore.update_task('transition_management_fallback_scenarios', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'scenario_identification': request.form.get('scenario_identification', ''),
            'mitigation_strategies': request.form.get('mitigation_strategies', ''),
            'system_capabilities': request.form.get('system_capabilities', ''),
            'validation_testing': request.form.get('validation_testing', '')
        }
        
        if not data['scenario_identification']:
            errors['scenario_identification'] = "Enter details about fallback scenario identification"
        if not data['mitigation_strategies']:
            errors['mitigation_strategies'] = "Enter details about mitigation strategies"
        if not data['system_capabilities']:
            errors['system_capabilities'] = "Enter details about system capabilities"
        if not data['validation_testing']:
            errors['validation_testing'] = "Enter details about validation testing"

        if not errors:
            ApplicationStore.update_task('transition_management_fallback_scenarios', {'answers': data})
            return redirect(url_for('transition_management.check_answers'))
            
    return render_template('assessment/transition-management/fallback-scenarios.html',
                         data=data,
                         errors=errors)

@bp.route('/transition-management/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    tasks = application.tasks
    if not tasks:
        ApplicationStore.update_tasks({})
        tasks = {}
    
    if request.method == 'POST':
        ApplicationStore.update_task('transition_management', {'completed': True})
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/transition-management/check-answers.html',
                         demand_protocols=tasks.get('transition_management_demand_protocols', {}).get('answers', {}) if tasks else {},
                         user_interface=tasks.get('transition_management_user_interface', {}).get('answers', {}) if tasks else {},
                         human_factors=tasks.get('transition_management_human_factors', {}).get('answers', {}) if tasks else {},
                         response_time=tasks.get('transition_management_response_time', {}).get('answers', {}) if tasks else {},
                         fallback_scenarios=tasks.get('transition_management_fallback_scenarios', {}).get('answers', {}) if tasks else {})
