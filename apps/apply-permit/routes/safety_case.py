from flask import Blueprint, render_template, request, session, redirect, url_for
from storage import ApplicationStore, TaskStatus

bp = Blueprint('safety_case', __name__)

@bp.route('/safety-case/start')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))
    
    # Initialize the safety case task if it doesn't exist
    task = application.tasks.get('safety_case')
    if not task:
        ApplicationStore.update_task('safety_case', {'answers': {}})
    
    return render_template('assessment/safety-case/start.html')

@bp.route('/safety-case/risk-assessment', methods=['GET', 'POST'])
def risk_assessment():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('safety_case')
    if not task:
        ApplicationStore.update_task('safety_case', {'answers': {}})
        task = {'answers': {}}

    # Get existing answers or initialize
    answers = task.get('answers', {}).get('risk_assessment', {})

    errors = {}
    if request.method == 'POST':
        hazard_identification = request.form.get('hazard_identification')
        risk_evaluation = request.form.get('risk_evaluation')
        control_measures = request.form.get('control_measures')
        
        # Validate required fields
        if not hazard_identification:
            errors['hazard_identification'] = "Enter details about how hazards were identified"
        if not risk_evaluation:
            errors['risk_evaluation'] = "Enter details about how risks were evaluated"
        if not control_measures:
            errors['control_measures'] = "Enter details about the control measures"

        if not errors:
            # Save answers and update task status
            answers.update({
                'hazard_identification': hazard_identification,
                'risk_evaluation': risk_evaluation,
                'control_measures': control_measures
            })
            task['answers']['risk_assessment'] = answers
            ApplicationStore.update_task('safety_case', task['answers'])
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('safety_case.hazard_analysis'))
            
    return render_template('assessment/safety-case/risk-assessment.html',
                         data=answers,
                         errors=errors)

@bp.route('/safety-case/hazard-analysis', methods=['GET', 'POST'])
def hazard_analysis():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('safety_case')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('hazard_analysis', {})

    errors = {}
    if request.method == 'POST':
        systematic_hazards = request.form.get('systematic_hazards')
        random_hazards = request.form.get('random_hazards')
        environmental_hazards = request.form.get('environmental_hazards')
        
        # Validate required fields
        if not systematic_hazards:
            errors['systematic_hazards'] = "Enter details about systematic hazards"
        if not random_hazards:
            errors['random_hazards'] = "Enter details about random hardware hazards"
        if not environmental_hazards:
            errors['environmental_hazards'] = "Enter details about environmental hazards"

        if not errors:
            # Save answers and update task status
            answers.update({
                'systematic_hazards': systematic_hazards,
                'random_hazards': random_hazards,
                'environmental_hazards': environmental_hazards
            })
            task.answers['hazard_analysis'] = answers
            ApplicationStore.update_task('safety_case', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('safety_case.safety_arguments'))
            
    return render_template('assessment/safety-case/hazard-analysis.html',
                         data=answers,
                         errors=errors)

@bp.route('/safety-case/safety-arguments', methods=['GET', 'POST'])
def safety_arguments():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('safety_case')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('safety_arguments', {})

    errors = {}
    if request.method == 'POST':
        overall_safety = request.form.get('overall_safety')
        specific_risks = request.form.get('specific_risks')
        supporting_evidence = request.form.get('supporting_evidence')
        
        # Validate required fields
        if not overall_safety:
            errors['overall_safety'] = "Enter your overall safety argument"
        if not specific_risks:
            errors['specific_risks'] = "Enter arguments for specific risks"
        if not supporting_evidence:
            errors['supporting_evidence'] = "Enter details about supporting evidence"

        if not errors:
            # Save answers and update task status
            answers.update({
                'overall_safety': overall_safety,
                'specific_risks': specific_risks,
                'supporting_evidence': supporting_evidence
            })
            task.answers['safety_arguments'] = answers
            ApplicationStore.update_task('safety_case', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('safety_case.validation_evidence'))
            
    return render_template('assessment/safety-case/safety-arguments.html',
                         data=answers,
                         errors=errors)

@bp.route('/safety-case/validation-evidence', methods=['GET', 'POST'])
def validation_evidence():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('safety_case')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('validation_evidence', {})

    errors = {}
    if request.method == 'POST':
        testing_results = request.form.get('testing_results')
        simulation_results = request.form.get('simulation_results')
        field_trials = request.form.get('field_trials')
        
        # Validate required fields
        if not testing_results:
            errors['testing_results'] = "Enter details about testing results"
        if not simulation_results:
            errors['simulation_results'] = "Enter details about simulation results"
        if not field_trials:
            errors['field_trials'] = "Enter details about field trials"

        if not errors:
            # Save answers and update task status
            answers.update({
                'testing_results': testing_results,
                'simulation_results': simulation_results,
                'field_trials': field_trials
            })
            task.answers['validation_evidence'] = answers
            ApplicationStore.update_task('safety_case', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('safety_case.safety_metrics'))
            
    return render_template('assessment/safety-case/validation-evidence.html',
                         data=answers,
                         errors=errors)

@bp.route('/safety-case/safety-metrics', methods=['GET', 'POST'])
def safety_metrics():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('safety_case')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('safety_metrics', {})

    errors = {}
    if request.method == 'POST':
        safety_targets = request.form.get('safety_targets')
        performance_metrics = request.form.get('performance_metrics')
        monitoring_methods = request.form.get('monitoring_methods')
        
        # Validate required fields
        if not safety_targets:
            errors['safety_targets'] = "Enter your safety targets"
        if not performance_metrics:
            errors['performance_metrics'] = "Enter your performance metrics"
        if not monitoring_methods:
            errors['monitoring_methods'] = "Enter your monitoring methods"

        if not errors:
            # Save answers and update task status
            answers.update({
                'safety_targets': safety_targets,
                'performance_metrics': performance_metrics,
                'monitoring_methods': monitoring_methods
            })
            task.answers['safety_metrics'] = answers
            ApplicationStore.update_task('safety_case', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('safety_case.check_answers'))
            
    return render_template('assessment/safety-case/safety-metrics.html',
                         data=answers,
                         errors=errors)

@bp.route('/safety-case/check-answers')
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('safety_case')
    if not task:
        return redirect(url_for('assessment.task_list'))

    return render_template('assessment/safety-case/check-answers.html',
                         data=task.answers)
