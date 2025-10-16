from flask import Blueprint, render_template, request, session, redirect, url_for
from werkzeug.utils import secure_filename
from storage import ApplicationStore, TaskStatus

bp = Blueprint('change_management', __name__)

@bp.route('/assessment/change-management/start')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    return render_template('assessment/change-management/start.html')

# Update Procedures Routes
@bp.route('/assessment/change-management/update-procedures/change-control', methods=['GET', 'POST'])
def change_control():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('change_control', {})

    if request.method == 'POST':
        control_process = request.form.get('control_process')
        approval_workflow = request.form.get('approval_workflow')
        documentation_requirements = request.form.get('documentation_requirements')

        # Validate required fields
        errors = {}
        if not control_process:
            errors['control_process'] = "Enter the change control process"
        if not approval_workflow:
            errors['approval_workflow'] = "Enter the approval workflow"
        if not documentation_requirements:
            errors['documentation_requirements'] = "Enter the documentation requirements"

        if not errors:
            # Save answers and update task status
            answers.update({
                'control_process': control_process,
                'approval_workflow': approval_workflow,
                'documentation_requirements': documentation_requirements
            })
            task.answers['change_control'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.impact_assessment'))

    return render_template('assessment/change-management/update-procedures/change-control.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/update-procedures/impact-assessment', methods=['GET', 'POST'])
def impact_assessment():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('impact_assessment', {})

    if request.method == 'POST':
        assessment_scope = request.form.get('assessment_scope')
        risk_evaluation = request.form.get('risk_evaluation')
        stakeholder_impact = request.form.get('stakeholder_impact')

        # Validate required fields
        errors = {}
        if not assessment_scope:
            errors['assessment_scope'] = "Enter the assessment scope"
        if not risk_evaluation:
            errors['risk_evaluation'] = "Enter the risk evaluation process"
        if not stakeholder_impact:
            errors['stakeholder_impact'] = "Enter the stakeholder impact analysis"

        if not errors:
            # Save answers and update task status
            answers.update({
                'assessment_scope': assessment_scope,
                'risk_evaluation': risk_evaluation,
                'stakeholder_impact': stakeholder_impact
            })
            task.answers['impact_assessment'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.testing_requirements'))

    return render_template('assessment/change-management/update-procedures/impact-assessment.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/update-procedures/testing-requirements', methods=['GET', 'POST'])
def testing_requirements():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('testing_requirements', {})

    if request.method == 'POST':
        test_types = request.form.get('test_types')
        test_environments = request.form.get('test_environments')
        validation_criteria = request.form.get('validation_criteria')

        # Validate required fields
        errors = {}
        if not test_types:
            errors['test_types'] = "Enter the types of tests required"
        if not test_environments:
            errors['test_environments'] = "Enter the test environments needed"
        if not validation_criteria:
            errors['validation_criteria'] = "Enter the validation criteria"

        if not errors:
            # Save answers and update task status
            answers.update({
                'test_types': test_types,
                'test_environments': test_environments,
                'validation_criteria': validation_criteria
            })
            task.answers['testing_requirements'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.rollout_procedures'))

    return render_template('assessment/change-management/update-procedures/testing-requirements.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/update-procedures/rollout-procedures', methods=['GET', 'POST'])
def rollout_procedures():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('rollout_procedures', {})

    if request.method == 'POST':
        deployment_strategy = request.form.get('deployment_strategy')
        communication_plan = request.form.get('communication_plan')
        monitoring_approach = request.form.get('monitoring_approach')

        # Validate required fields
        errors = {}
        if not deployment_strategy:
            errors['deployment_strategy'] = "Enter the deployment strategy"
        if not communication_plan:
            errors['communication_plan'] = "Enter the communication plan"
        if not monitoring_approach:
            errors['monitoring_approach'] = "Enter the monitoring approach"

        if not errors:
            # Save answers and update task status
            answers.update({
                'deployment_strategy': deployment_strategy,
                'communication_plan': communication_plan,
                'monitoring_approach': monitoring_approach
            })
            task.answers['rollout_procedures'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.rollback_capabilities'))

    return render_template('assessment/change-management/update-procedures/rollout-procedures.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/update-procedures/rollback-capabilities', methods=['GET', 'POST'])
def rollback_capabilities():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('rollback_capabilities', {})

    if request.method == 'POST':
        rollback_process = request.form.get('rollback_process')
        data_recovery = request.form.get('data_recovery')
        system_restoration = request.form.get('system_restoration')

        # Validate required fields
        errors = {}
        if not rollback_process:
            errors['rollback_process'] = "Enter the rollback process"
        if not data_recovery:
            errors['data_recovery'] = "Enter the data recovery procedures"
        if not system_restoration:
            errors['system_restoration'] = "Enter the system restoration process"

        if not errors:
            # Save answers and update task status
            answers.update({
                'rollback_process': rollback_process,
                'data_recovery': data_recovery,
                'system_restoration': system_restoration
            })
            task.answers['rollback_capabilities'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.update_procedures_check'))

    return render_template('assessment/change-management/update-procedures/rollback-capabilities.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/update-procedures/check-answers', methods=['GET'])
def update_procedures_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    return render_template('assessment/change-management/update-procedures/check-answers.html',
                         data=task.answers)

# Continuous Improvement Routes
@bp.route('/assessment/change-management/continuous-improvement/performance-monitoring', methods=['GET', 'POST'])
def performance_monitoring():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('performance_monitoring', {})

    if request.method == 'POST':
        monitoring_metrics = request.form.get('monitoring_metrics')
        data_collection = request.form.get('data_collection')
        analysis_methods = request.form.get('analysis_methods')

        # Validate required fields
        errors = {}
        if not monitoring_metrics:
            errors['monitoring_metrics'] = "Enter the monitoring metrics"
        if not data_collection:
            errors['data_collection'] = "Enter the data collection process"
        if not analysis_methods:
            errors['analysis_methods'] = "Enter the analysis methods"

        if not errors:
            # Save answers and update task status
            answers.update({
                'monitoring_metrics': monitoring_metrics,
                'data_collection': data_collection,
                'analysis_methods': analysis_methods
            })
            task.answers['performance_monitoring'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.feedback_mechanisms'))

    return render_template('assessment/change-management/continuous-improvement/performance-monitoring.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/continuous-improvement/feedback-mechanisms', methods=['GET', 'POST'])
def feedback_mechanisms():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('feedback_mechanisms', {})

    if request.method == 'POST':
        feedback_channels = request.form.get('feedback_channels')
        stakeholder_engagement = request.form.get('stakeholder_engagement')
        response_process = request.form.get('response_process')

        # Validate required fields
        errors = {}
        if not feedback_channels:
            errors['feedback_channels'] = "Enter the feedback channels"
        if not stakeholder_engagement:
            errors['stakeholder_engagement'] = "Enter the stakeholder engagement process"
        if not response_process:
            errors['response_process'] = "Enter the response process"

        if not errors:
            # Save answers and update task status
            answers.update({
                'feedback_channels': feedback_channels,
                'stakeholder_engagement': stakeholder_engagement,
                'response_process': response_process
            })
            task.answers['feedback_mechanisms'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.improvement_processes'))

    return render_template('assessment/change-management/continuous-improvement/feedback-mechanisms.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/continuous-improvement/improvement-processes', methods=['GET', 'POST'])
def improvement_processes():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('improvement_processes', {})

    if request.method == 'POST':
        process_identification = request.form.get('process_identification')
        implementation_approach = request.form.get('implementation_approach')
        evaluation_methods = request.form.get('evaluation_methods')

        # Validate required fields
        errors = {}
        if not process_identification:
            errors['process_identification'] = "Enter the process identification method"
        if not implementation_approach:
            errors['implementation_approach'] = "Enter the implementation approach"
        if not evaluation_methods:
            errors['evaluation_methods'] = "Enter the evaluation methods"

        if not errors:
            # Save answers and update task status
            answers.update({
                'process_identification': process_identification,
                'implementation_approach': implementation_approach,
                'evaluation_methods': evaluation_methods
            })
            task.answers['improvement_processes'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.review_procedures'))

    return render_template('assessment/change-management/continuous-improvement/improvement-processes.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/continuous-improvement/review-procedures', methods=['GET', 'POST'])
def review_procedures():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('review_procedures', {})

    if request.method == 'POST':
        review_frequency = request.form.get('review_frequency')
        review_scope = request.form.get('review_scope')
        documentation_process = request.form.get('documentation_process')

        # Validate required fields
        errors = {}
        if not review_frequency:
            errors['review_frequency'] = "Enter the review frequency"
        if not review_scope:
            errors['review_scope'] = "Enter the review scope"
        if not documentation_process:
            errors['documentation_process'] = "Enter the documentation process"

        if not errors:
            # Save answers and update task status
            answers.update({
                'review_frequency': review_frequency,
                'review_scope': review_scope,
                'documentation_process': documentation_process
            })
            task.answers['review_procedures'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.update_protocols'))

    return render_template('assessment/change-management/continuous-improvement/review-procedures.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/continuous-improvement/update-protocols', methods=['GET', 'POST'])
def update_protocols():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('update_protocols', {})

    if request.method == 'POST':
        protocol_updates = request.form.get('protocol_updates')
        version_control = request.form.get('version_control')
        communication_strategy = request.form.get('communication_strategy')

        # Validate required fields
        errors = {}
        if not protocol_updates:
            errors['protocol_updates'] = "Enter the protocol update process"
        if not version_control:
            errors['version_control'] = "Enter the version control process"
        if not communication_strategy:
            errors['communication_strategy'] = "Enter the communication strategy"

        if not errors:
            # Save answers and update task status
            answers.update({
                'protocol_updates': protocol_updates,
                'version_control': version_control,
                'communication_strategy': communication_strategy
            })
            task.answers['update_protocols'] = answers
            ApplicationStore.update_task('change_management', task.answers)
            
            if 'save_and_continue' in request.form:
                return redirect(url_for('change_management.continuous_improvement_check'))

    return render_template('assessment/change-management/continuous-improvement/update-protocols.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/change-management/continuous-improvement/check-answers', methods=['GET'])
def continuous_improvement_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('change_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    return render_template('assessment/change-management/continuous-improvement/check-answers.html',
                         data=task.answers)
