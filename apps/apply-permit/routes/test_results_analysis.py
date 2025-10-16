from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore

bp = Blueprint('testing_results', __name__, url_prefix='/assessment/testing-results')

@bp.route('/start')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})

    return render_template('assessment/test-results-analysis/start.html')

@bp.route('/safety-performance', methods=['GET', 'POST'])
def safety_performance():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})
        task = {'answers': {}}

    errors = {}
    data = task.get('answers', {}).get('safety_performance', {})
    
    if request.method == 'POST':
        data = {
            'incident_rates': request.form.get('incident_rates', ''),
            'system_reliability': request.form.get('system_reliability', ''),
            'performance_metrics': request.form.get('performance_metrics', '')
        }
        
        if not data['incident_rates']:
            errors['incident_rates'] = "Enter details about incident rates"
        if not data['system_reliability']:
            errors['system_reliability'] = "Enter details about system reliability"
        if not data['performance_metrics']:
            errors['performance_metrics'] = "Enter details about performance metrics"

        if not errors:
            answers = task.get('answers', {})
            answers['safety_performance'] = data
            ApplicationStore.update_task('test_results_analysis', {'answers': answers})
            return redirect(url_for('testing_results.scenario_testing'))
            
    return render_template('assessment/test-results-analysis/safety-performance.html',
                         data=data,
                         errors=errors)

@bp.route('/scenario-testing', methods=['GET', 'POST'])
def scenario_testing():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})
        task = {'answers': {}}

    errors = {}
    data = task.get('answers', {}).get('scenario_testing', {})
    
    if request.method == 'POST':
        data = {
            'test_scenarios': request.form.get('test_scenarios', ''),
            'coverage_analysis': request.form.get('coverage_analysis', ''),
            'test_results': request.form.get('test_results', '')
        }
        
        if not data['test_scenarios']:
            errors['test_scenarios'] = "Enter details about test scenarios"
        if not data['coverage_analysis']:
            errors['coverage_analysis'] = "Enter details about coverage analysis"
        if not data['test_results']:
            errors['test_results'] = "Enter details about test results"

        if not errors:
            answers = task.get('answers', {})
            answers['scenario_testing'] = data
            ApplicationStore.update_task('test_results_analysis', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('testing_results.check_answers'))
            return redirect(url_for('testing_results.real_world_trials'))
            
    return render_template('assessment/test-results-analysis/scenario-testing.html',
                         data=data,
                         errors=errors)

@bp.route('/real-world-trials', methods=['GET', 'POST'])
def real_world_trials():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})
        task = {'answers': {}}

    errors = {}
    data = task.get('answers', {}).get('real_world_trials', {})
    
    if request.method == 'POST':
        data = {
            'trial_locations': request.form.get('trial_locations', ''),
            'operational_data': request.form.get('operational_data', ''),
            'user_feedback': request.form.get('user_feedback', '')
        }
        
        if not data['trial_locations']:
            errors['trial_locations'] = "Enter details about trial locations"
        if not data['operational_data']:
            errors['operational_data'] = "Enter details about operational data"
        if not data['user_feedback']:
            errors['user_feedback'] = "Enter details about user feedback"

        if not errors:
            answers = task.get('answers', {})
            answers['real_world_trials'] = data
            ApplicationStore.update_task('test_results_analysis', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('testing_results.check_answers'))
            return redirect(url_for('testing_results.edge_cases'))
            
    return render_template('assessment/test-results-analysis/real-world-trials.html',
                         data=data,
                         errors=errors)

@bp.route('/edge-cases', methods=['GET', 'POST'])
def edge_cases():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})
        task = {'answers': {}}

    errors = {}
    data = task.get('answers', {}).get('edge_cases', {})
    
    if request.method == 'POST':
        data = {
            'identified_cases': request.form.get('identified_cases', ''),
            'handling_methods': request.form.get('handling_methods', ''),
            'validation_results': request.form.get('validation_results', '')
        }
        
        if not data['identified_cases']:
            errors['identified_cases'] = "Enter details about edge case scenarios"
        if not data['handling_methods']:
            errors['handling_methods'] = "Enter details about handling methods"
        if not data['validation_results']:
            errors['validation_results'] = "Enter details about validation results"

        if not errors:
            answers = task.get('answers', {})
            answers['edge_cases'] = data
            ApplicationStore.update_task('test_results_analysis', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('testing_results.check_answers'))
            return redirect(url_for('testing_results.emergency_testing'))
            
    return render_template('assessment/test-results-analysis/edge-cases.html',
                         data=data,
                         errors=errors)

@bp.route('/emergency-testing', methods=['GET', 'POST'])
def emergency_testing():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})
        task = {'answers': {}}

    errors = {}
    data = task.get('answers', {}).get('emergency_testing', {})
    
    if request.method == 'POST':
        data = {
            'emergency_scenarios': request.form.get('emergency_scenarios', ''),
            'response_times': request.form.get('response_times', ''),
            'effectiveness': request.form.get('effectiveness', '')
        }
        
        if not data['emergency_scenarios']:
            errors['emergency_scenarios'] = "Enter details about emergency scenarios"
        if not data['response_times']:
            errors['response_times'] = "Enter details about response times"
        if not data['effectiveness']:
            errors['effectiveness'] = "Enter details about effectiveness"

        if not errors:
            answers = task.get('answers', {})
            answers['emergency_testing'] = data
            ApplicationStore.update_task('test_results_analysis', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('testing_results.check_answers'))
            return redirect(url_for('testing_results.check_answers'))
            
    return render_template('assessment/test-results-analysis/emergency-testing.html',
                         data=data,
                         errors=errors)

@bp.route('/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('test_results_analysis')
    if not task:
        ApplicationStore.update_task('test_results_analysis', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        # Mark the task as completed
        ApplicationStore.update_task('test_results_analysis', {'completed': True})
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/test-results-analysis/check-answers.html',
                         safety_performance=task.get('answers', {}).get('safety_performance', {}),
                         scenario_testing=task.get('answers', {}).get('scenario_testing', {}),
                         real_world_trials=task.get('answers', {}).get('real_world_trials', {}),
                         edge_cases=task.get('answers', {}).get('edge_cases', {}),
                         emergency_testing=task.get('answers', {}).get('emergency_testing', {}))
