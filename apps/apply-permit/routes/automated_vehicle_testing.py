from flask import Blueprint, render_template, request, redirect, url_for, current_app
from werkzeug.utils import secure_filename
from storage import ApplicationStore
import os

bp = Blueprint('automated_vehicle_testing', __name__)

@bp.route('/assessment/automated-vehicle-testing')
def automated_vehicle_testing_start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/automated-vehicle-testing/automated-vehicle-testing.html')

@bp.route('/assessment/automated-vehicle-testing/test-protocols', methods=['GET', 'POST'])
def test_protocols():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('protocols', {})
    
    if request.method == 'POST':
        errors = {}
        test_methodology = request.form.get('test_methodology')
        test_coverage = request.form.get('test_coverage')
        
        if not test_methodology:
            errors['test_methodology'] = 'Enter your testing methodology'
        if not test_coverage:
            errors['test_coverage'] = 'Enter your test coverage approach'
            
        if errors:
            return render_template('assessment/automated-vehicle-testing/test-protocols-and-procedures.html',
                                data=request.form,
                                errors=errors)
        
        data = {
            'test_methodology': test_methodology,
            'test_coverage': test_coverage
        }
        
        if 'test_procedures' in request.files:
            file = request.files['test_procedures']
            if file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                data['test_procedures_file'] = filename

        ApplicationStore.update_task('automated_vehicle_testing', data)
        
        return_to = request.args.get('return_to')
        if return_to == 'check_answers':
            return redirect(url_for('automated_vehicle_testing.check_answers'))
        return redirect(url_for('automated_vehicle_testing.test_environment'))
    
    return render_template('assessment/automated-vehicle-testing/test-protocols-and-procedures.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/automated-vehicle-testing/test-environment', methods=['GET', 'POST'])
def test_environment():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('environment', {})
    
    if request.method == 'POST':
        errors = {}
        test_facilities = request.form.get('test_facilities')
        test_conditions = request.form.get('test_conditions')
        
        if not test_facilities:
            errors['test_facilities'] = 'Enter your test facilities'
        if not test_conditions:
            errors['test_conditions'] = 'Enter your test conditions'
            
        if errors:
            return render_template('assessment/automated-vehicle-testing/test-environment-details.html',
                                data=request.form,
                                errors=errors)
        
        data = {
            'test_facilities': test_facilities,
            'test_conditions': test_conditions
        }
        
        if 'environment_map' in request.files:
            file = request.files['environment_map']
            if file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                data['environment_map_file'] = filename

        ApplicationStore.update_task('automated_vehicle_testing', data)
        
        return_to = request.args.get('return_to')
        if return_to == 'check_answers':
            return redirect(url_for('automated_vehicle_testing.check_answers'))
        return redirect(url_for('automated_vehicle_testing.performance_testing'))
    
    return render_template('assessment/automated-vehicle-testing/test-environment-details.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/automated-vehicle-testing/performance-data', methods=['GET', 'POST'])
def performance_testing():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('performance', {})
    
    if request.method == 'POST':
        errors = {}
        performance_metrics = request.form.get('performance_metrics')
        performance_analysis = request.form.get('performance_analysis')
        
        if not performance_metrics:
            errors['performance_metrics'] = 'Enter your performance metrics'
        if not performance_analysis:
            errors['performance_analysis'] = 'Explain how you analyze and validate performance data'
            
        if errors:
            return render_template('assessment/automated-vehicle-testing/performance-data.html',
                                data=request.form,
                                errors=errors)
        
        data = {
            'performance_metrics': performance_metrics,
            'performance_analysis': performance_analysis
        }
        
        if 'performance_data' in request.files:
            file = request.files['performance_data']
            if file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                data['performance_data_file'] = filename

        answers.update(data)
        ApplicationStore.update_task('automated_vehicle_testing', {'performance': answers})
        
        return_to = request.args.get('return_to')
        if return_to == 'check_answers':
            return redirect(url_for('automated_vehicle_testing.check_answers'))
        return redirect(url_for('automated_vehicle_testing.edge_case_handling'))
    
    return render_template('assessment/automated-vehicle-testing/performance-data.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/automated-vehicle-testing/edge-cases', methods=['GET', 'POST'])
def edge_case_handling():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('edge_cases', {})
    
    if request.method == 'POST':
        errors = {}
        edge_case_identification = request.form.get('edge_case_identification')
        edge_case_scenarios = request.form.get('edge_case_scenarios')
        
        if not edge_case_identification:
            errors['edge_case_identification'] = 'Explain how you identify and categorize edge cases'
        if not edge_case_scenarios:
            errors['edge_case_scenarios'] = 'Describe the edge case scenarios you have tested'
            
        if errors:
            return render_template('assessment/automated-vehicle-testing/edge-case-handling.html',
                                data=request.form,
                                errors=errors)
        
        data = {
            'edge_case_identification': edge_case_identification,
            'edge_case_scenarios': edge_case_scenarios
        }
        
        if 'edge_case_results' in request.files:
            file = request.files['edge_case_results']
            if file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                data['edge_case_results_file'] = filename

        # Update the edge_cases section in task answers
        answers.update(data)
        ApplicationStore.update_task('automated_vehicle_testing', {'edge_cases': answers})
        
        return_to = request.args.get('return_to')
        if return_to == 'check_answers':
            return redirect(url_for('automated_vehicle_testing.check_answers'))
        return redirect(url_for('automated_vehicle_testing.failure_modes_testing'))
    
    return render_template('assessment/automated-vehicle-testing/edge-case-handling.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/automated-vehicle-testing/failure-modes', methods=['GET', 'POST'])
def failure_modes_testing():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('failure_modes', {})
    
    if request.method == 'POST':
        errors = {}
        failure_mode_analysis = request.form.get('failure_mode_analysis')
        failure_mode_testing = request.form.get('failure_mode_testing')
        recovery_procedures = request.form.get('recovery_procedures')
        
        if not failure_mode_analysis:
            errors['failure_mode_analysis'] = 'Explain how you analyze potential failure modes'
        if not failure_mode_testing:
            errors['failure_mode_testing'] = 'Describe what failure modes have been tested'
        if not recovery_procedures:
            errors['recovery_procedures'] = 'Describe your failure recovery procedures'
            
        if errors:
            return render_template('assessment/automated-vehicle-testing/failure-mode-analysis.html',
                                data=request.form,
                                errors=errors)
        
        data = {
            'failure_mode_analysis': failure_mode_analysis,
            'failure_mode_testing': failure_mode_testing,
            'recovery_procedures': recovery_procedures
        }
        
        if 'failure_mode_results' in request.files:
            file = request.files['failure_mode_results']
            if file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                data['failure_mode_results_file'] = filename

        # Update the failure_modes section in task answers
        answers.update(data)
        ApplicationStore.update_task('automated_vehicle_testing', {'failure_modes': answers})
        
        return_to = request.args.get('return_to')
        if return_to == 'check_answers':
            return redirect(url_for('automated_vehicle_testing.check_answers'))
        return redirect(url_for('assessment.task_list'))
    
    return render_template('assessment/automated-vehicle-testing/failure-mode-analysis.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/automated-vehicle-testing/check-answers')
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automated_vehicle_testing')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/automated-vehicle-testing/check-answers.html',
                         task=task)
