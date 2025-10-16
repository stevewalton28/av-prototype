from flask import Blueprint, render_template, request, session, redirect, url_for
from werkzeug.utils import secure_filename
from storage import ApplicationStore, TaskStatus

bp = Blueprint('data_management', __name__)

@bp.route('/assessment/data-management', methods=['GET', 'POST'])
def data_management_start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    if request.method == 'POST':
        # Initialize the task with empty answers
        ApplicationStore.update_task('data_management', {'answers': {}})
        return redirect(url_for('data_management.data_formats'))

    return render_template('assessment/data-management/data-management.html')

# Information Sharing Routes
@bp.route('/assessment/data-management/data-formats', methods=['GET', 'POST'])
def data_formats():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('data_management')
    if not task:
        ApplicationStore.update_task('data_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('data_formats', {})
    errors = {}

    if request.method == 'POST':
        standard_formats = request.form.get('standard_formats')
        data_structure = request.form.get('data_structure')
        compatibility = request.form.get('compatibility')

        if not standard_formats:
            errors['standard_formats'] = "Enter the standard data formats used"
        if not data_structure:
            errors['data_structure'] = "Enter the data structure details"
        if not compatibility:
            errors['compatibility'] = "Enter the compatibility information"

        if not errors:
            answers = task.get('answers', {})
            answers['data_formats'] = {
                'standard_formats': standard_formats,
                'data_structure': data_structure,
                'compatibility': compatibility
            }
            ApplicationStore.update_task('data_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.information_sharing_check'))
            return redirect(url_for('data_management.sharing_mechanisms'))
            
    return render_template('assessment/data-management/data-formats.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/data-management/sharing-mechanisms', methods=['GET', 'POST'])
def sharing_mechanisms():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('data_management')
    if not task:
        ApplicationStore.update_task('data_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('sharing_mechanisms', {})
    errors = {}

    if request.method == 'POST':
        transfer_methods = request.form.get('transfer_methods')
        security_protocols = request.form.get('security_protocols')
        verification_process = request.form.get('verification_process')

        if not transfer_methods:
            errors['transfer_methods'] = "Enter the data transfer methods"
        if not security_protocols:
            errors['security_protocols'] = "Enter the security protocols"
        if not verification_process:
            errors['verification_process'] = "Enter the verification process"

        if not errors:
            answers = task.get('answers', {})
            answers['sharing_mechanisms'] = {
                'transfer_methods': transfer_methods,
                'security_protocols': security_protocols,
                'verification_process': verification_process
            }
            ApplicationStore.update_task('data_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.information_sharing_check'))
            return redirect(url_for('data_management.access_controls'))

    return render_template('assessment/data-management/sharing-mechanisms.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/data-management/access-controls', methods=['GET', 'POST'])
def access_controls():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('data_management')
    if not task:
        ApplicationStore.update_task('data_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('access_controls', {})
    errors = {}

    if request.method == 'POST':
        authentication = request.form.get('authentication')
        authorization_levels = request.form.get('authorization_levels')
        access_monitoring = request.form.get('access_monitoring')

        if not authentication:
            errors['authentication'] = "Enter the authentication methods"
        if not authorization_levels:
            errors['authorization_levels'] = "Enter the authorization levels"
        if not access_monitoring:
            errors['access_monitoring'] = "Enter the access monitoring details"

        if not errors:
            # Get the latest task data
            task = application.tasks.get('data_management')
            if not task:
                # Initialize with empty answers if task doesn't exist
                task = {'answers': {}}
            
            # Ensure we have the answers dict
            answers = task.get('answers', {})
            
            # Update just the access_controls section
            answers['access_controls'] = {
                'authentication': authentication,
                'authorization_levels': authorization_levels,
                'access_monitoring': access_monitoring
            }
            
            # Update the task with all answers
            ApplicationStore.update_task('data_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.information_sharing_check'))
            return redirect(url_for('data_management.privacy_protections'))

    return render_template('assessment/data-management/access-controls.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/data-management/privacy-protections', methods=['GET', 'POST'])
def privacy_protections():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('data_management')
    if not task:
        ApplicationStore.update_task('data_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('privacy_protections', {})
    errors = {}

    if request.method == 'POST':
        data_anonymization = request.form.get('data_anonymization')
        consent_management = request.form.get('consent_management')
        privacy_controls = request.form.get('privacy_controls')

        if not data_anonymization:
            errors['data_anonymization'] = "Enter the data anonymization methods"
        if not consent_management:
            errors['consent_management'] = "Enter the consent management process"
        if not privacy_controls:
            errors['privacy_controls'] = "Enter the privacy controls"

        if not errors:
            # Get the latest task data
            task = application.tasks.get('data_management')
            if not task:
                # Initialize with empty answers if task doesn't exist
                task = {'answers': {}}
            
            # Ensure we have the answers dict
            answers = task.get('answers', {})
            
            # Update just the privacy_protections section
            answers['privacy_protections'] = {
                'data_anonymization': data_anonymization,
                'consent_management': consent_management,
                'privacy_controls': privacy_controls
            }
            
            # Update the task with all answers
            ApplicationStore.update_task('data_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.information_sharing_check'))
            return redirect(url_for('data_management.retention_policies'))

    return render_template('assessment/data-management/privacy-protections.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/data-management/retention-policies', methods=['GET', 'POST'])
def retention_policies():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('data_management')
    if not task:
        ApplicationStore.update_task('data_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('retention_policies', {})
    errors = {}

    if request.method == 'POST':
        retention_periods = request.form.get('retention_periods')
        archival_process = request.form.get('archival_process')
        deletion_procedures = request.form.get('deletion_procedures')

        if not retention_periods:
            errors['retention_periods'] = "Enter the data retention periods"
        if not archival_process:
            errors['archival_process'] = "Enter the archival process"
        if not deletion_procedures:
            errors['deletion_procedures'] = "Enter the deletion procedures"

        if not errors:
            # Get the latest task data
            task = application.tasks.get('data_management')
            if not task:
                # Initialize with empty answers if task doesn't exist
                task = {'answers': {}}
            
            # Ensure we have the answers dict
            answers = task.get('answers', {})
            
            # Update just the retention_policies section
            answers['retention_policies'] = {
                'retention_periods': retention_periods,
                'archival_process': archival_process,
                'deletion_procedures': deletion_procedures
            }
            
            # Update the task with all answers
            ApplicationStore.update_task('data_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.information_sharing_check'))
            return redirect(url_for('data_management.information_sharing_check'))

    return render_template('assessment/data-management/retention-policies.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/data-management/information-sharing/check-answers', methods=['GET', 'POST'])
def information_sharing_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        ApplicationStore.update_task('data_management', {'answers': {}})
        task = {'answers': {}}

    if request.method == 'POST':
        ApplicationStore.update_task('data_management', {'completed': True})
        return redirect(url_for('assessment.task_list'))

    return render_template('assessment/data-management/information-sharing/check-answers.html',
                         data=task.get('answers', {}))

# Monitoring Systems Routes
@bp.route('/assessment/data-management/monitoring-systems/monitoring-capabilities', methods=['GET', 'POST'])
def monitoring_capabilities():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('monitoring_capabilities', {})

    if request.method == 'POST':
        errors = {}
        monitoring_tools = request.form.get('monitoring_tools')
        data_collection = request.form.get('data_collection')
        analysis_methods = request.form.get('analysis_methods')

        if not monitoring_tools:
            errors['monitoring_tools'] = "Enter the monitoring tools used"
        if not data_collection:
            errors['data_collection'] = "Enter the data collection methods"
        if not analysis_methods:
            errors['analysis_methods'] = "Enter the analysis methods"

        if not errors:
            data = {
                'monitoring_tools': monitoring_tools,
                'data_collection': data_collection,
                'analysis_methods': analysis_methods
            }
            ApplicationStore.update_task('data_management', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.monitoring_check'))
            return redirect(url_for('data_management.performance_metrics'))

    return render_template('assessment/data-management/monitoring-systems/monitoring-capabilities.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/data-management/monitoring-systems/performance-metrics', methods=['GET', 'POST'])
def performance_metrics():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('performance_metrics', {})

    if request.method == 'POST':
        errors = {}
        key_metrics = request.form.get('key_metrics')
        measurement_methods = request.form.get('measurement_methods')
        reporting_frequency = request.form.get('reporting_frequency')

        if not key_metrics:
            errors['key_metrics'] = "Enter the key performance metrics"
        if not measurement_methods:
            errors['measurement_methods'] = "Enter the measurement methods"
        if not reporting_frequency:
            errors['reporting_frequency'] = "Enter the reporting frequency"

        if not errors:
            data = {
                'key_metrics': key_metrics,
                'measurement_methods': measurement_methods,
                'reporting_frequency': reporting_frequency
            }
            ApplicationStore.update_task('data_management', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.monitoring_check'))
            return redirect(url_for('data_management.alert_mechanisms'))

    return render_template('assessment/data-management/monitoring-systems/performance-metrics.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/data-management/monitoring-systems/alert-mechanisms', methods=['GET', 'POST'])
def alert_mechanisms():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('alert_mechanisms', {})

    if request.method == 'POST':
        errors = {}
        alert_types = request.form.get('alert_types')
        notification_methods = request.form.get('notification_methods')
        escalation_procedures = request.form.get('escalation_procedures')

        if not alert_types:
            errors['alert_types'] = "Enter the types of alerts"
        if not notification_methods:
            errors['notification_methods'] = "Enter the notification methods"
        if not escalation_procedures:
            errors['escalation_procedures'] = "Enter the escalation procedures"

        if not errors:
            data = {
                'alert_types': alert_types,
                'notification_methods': notification_methods,
                'escalation_procedures': escalation_procedures
            }
            ApplicationStore.update_task('data_management', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.monitoring_check'))
            return redirect(url_for('data_management.reporting_procedures'))

    return render_template('assessment/data-management/monitoring-systems/alert-mechanisms.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/data-management/monitoring-systems/reporting-procedures', methods=['GET', 'POST'])
def reporting_procedures():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('reporting_procedures', {})

    if request.method == 'POST':
        errors = {}
        report_types = request.form.get('report_types')
        generation_frequency = request.form.get('generation_frequency')
        distribution_methods = request.form.get('distribution_methods')

        if not report_types:
            errors['report_types'] = "Enter the types of reports"
        if not generation_frequency:
            errors['generation_frequency'] = "Enter the report generation frequency"
        if not distribution_methods:
            errors['distribution_methods'] = "Enter the distribution methods"

        if not errors:
            data = {
                'report_types': report_types,
                'generation_frequency': generation_frequency,
                'distribution_methods': distribution_methods
            }
            ApplicationStore.update_task('data_management', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.monitoring_check'))
            return redirect(url_for('data_management.analysis_tools'))

    return render_template('assessment/data-management/monitoring-systems/reporting-procedures.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/data-management/monitoring-systems/analysis-tools', methods=['GET', 'POST'])
def analysis_tools():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('analysis_tools', {})

    if request.method == 'POST':
        errors = {}
        tool_types = request.form.get('tool_types')
        analysis_capabilities = request.form.get('analysis_capabilities')
        data_visualization = request.form.get('data_visualization')

        if not tool_types:
            errors['tool_types'] = "Enter the types of analysis tools"
        if not analysis_capabilities:
            errors['analysis_capabilities'] = "Enter the analysis capabilities"
        if not data_visualization:
            errors['data_visualization'] = "Enter the data visualization methods"

        if not errors:
            data = {
                'tool_types': tool_types,
                'analysis_capabilities': analysis_capabilities,
                'data_visualization': data_visualization
            }
            ApplicationStore.update_task('data_management', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('data_management.monitoring_check'))
            return redirect(url_for('data_management.monitoring_check'))

    return render_template('assessment/data-management/monitoring-systems/analysis-tools.html',
                         data=answers,
                         errors={})

@bp.route('/assessment/data-management/monitoring-systems/check-answers', methods=['GET'])
def monitoring_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('data_management')
    if not task:
        return redirect(url_for('assessment.task_list'))

    return render_template('assessment/data-management/monitoring-systems/check-answers.html',
                         data=task.answers)
