from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore, TaskStatus

bp = Blueprint('information_management', __name__)

@bp.route('/assessment/information-management')
def information_management_start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
    
    return render_template('assessment/information-management/start.html')

@bp.route('/assessment/information-management/start', methods=['POST'])
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
    
    return redirect(url_for('information_management.data_collection'))

@bp.route('/assessment/information-management/data-collection', methods=['GET', 'POST'])
def data_collection():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('data_collection', {})
    errors = {}

    if request.method == 'POST':
        data_types = request.form.get('data_types')
        collection_methods = request.form.get('collection_methods')
        data_quality = request.form.get('data_quality')
        storage_systems = request.form.get('storage_systems')
        
        if not data_types:
            errors['data_types'] = "Enter details about the types of data collected"
        if not collection_methods:
            errors['collection_methods'] = "Enter details about data collection methods"
        if not data_quality:
            errors['data_quality'] = "Enter details about data quality measures"
        if not storage_systems:
            errors['storage_systems'] = "Enter details about data storage systems"

        if not errors:
            answers = task.get('answers', {})
            answers['data_collection'] = {
                'data_types': data_types,
                'collection_methods': collection_methods,
                'data_quality': data_quality,
                'storage_systems': storage_systems
            }
            ApplicationStore.update_task('information_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('information_management.check_answers'))
            return redirect(url_for('information_management.information_sharing'))
            
    return render_template('assessment/information-management/data-collection.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/information-management/information-sharing', methods=['GET', 'POST'])
def information_sharing():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('information_sharing', {})
    errors = {}

    if request.method == 'POST':
        sharing_procedures = request.form.get('sharing_procedures')
        stakeholder_access = request.form.get('stakeholder_access')
        data_formats = request.form.get('data_formats')
        confidentiality = request.form.get('confidentiality')
        
        if not sharing_procedures:
            errors['sharing_procedures'] = "Enter details about information sharing procedures"
        if not stakeholder_access:
            errors['stakeholder_access'] = "Enter details about stakeholder access"
        if not data_formats:
            errors['data_formats'] = "Enter details about data formats"
        if not confidentiality:
            errors['confidentiality'] = "Enter details about confidentiality measures"

        if not errors:
            answers = task.get('answers', {})
            answers['information_sharing'] = {
                'sharing_procedures': sharing_procedures,
                'stakeholder_access': stakeholder_access,
                'data_formats': data_formats,
                'confidentiality': confidentiality
            }
            ApplicationStore.update_task('information_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('information_management.check_answers'))
            return redirect(url_for('information_management.security_measures'))
            
    return render_template('assessment/information-management/information-sharing.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/information-management/security-measures', methods=['GET', 'POST'])
def security_measures():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('security_measures', {})
    errors = {}

    if request.method == 'POST':
        technical_controls = request.form.get('technical_controls')
        access_control = request.form.get('access_control')
        incident_response = request.form.get('incident_response')
        security_monitoring = request.form.get('security_monitoring')
        
        if not technical_controls:
            errors['technical_controls'] = "Enter details about technical controls"
        if not access_control:
            errors['access_control'] = "Enter details about access control"
        if not incident_response:
            errors['incident_response'] = "Enter details about incident response"
        if not security_monitoring:
            errors['security_monitoring'] = "Enter details about security monitoring"

        if not errors:
            answers = task.get('answers', {})
            answers['security_measures'] = {
                'technical_controls': technical_controls,
                'access_control': access_control,
                'incident_response': incident_response,
                'security_monitoring': security_monitoring
            }
            ApplicationStore.update_task('information_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('information_management.check_answers'))
            return redirect(url_for('information_management.privacy_protection'))
            
    return render_template('assessment/information-management/security-measures.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/information-management/privacy-protection', methods=['GET', 'POST'])
def privacy_protection():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('privacy_protection', {})
    errors = {}

    if request.method == 'POST':
        privacy_principles = request.form.get('privacy_principles')
        data_minimization = request.form.get('data_minimization')
        consent_management = request.form.get('consent_management')
        rights_management = request.form.get('rights_management')
        
        if not privacy_principles:
            errors['privacy_principles'] = "Enter details about privacy principles"
        if not data_minimization:
            errors['data_minimization'] = "Enter details about data minimization"
        if not consent_management:
            errors['consent_management'] = "Enter details about consent management"
        if not rights_management:
            errors['rights_management'] = "Enter details about rights management"

        if not errors:
            answers = task.get('answers', {})
            answers['privacy_protection'] = {
                'privacy_principles': privacy_principles,
                'data_minimization': data_minimization,
                'consent_management': consent_management,
                'rights_management': rights_management
            }
            ApplicationStore.update_task('information_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('information_management.check_answers'))
            return redirect(url_for('information_management.record_keeping'))
            
    return render_template('assessment/information-management/privacy-protection.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/information-management/record-keeping', methods=['GET', 'POST'])
def record_keeping():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
        task = {'answers': {}}

    answers = task.get('answers', {}).get('record_keeping', {})
    errors = {}

    if request.method == 'POST':
        record_types = request.form.get('record_types')
        retention_periods = request.form.get('retention_periods')
        archival_procedures = request.form.get('archival_procedures')
        retrieval_systems = request.form.get('retrieval_systems')
        
        if not record_types:
            errors['record_types'] = "Enter details about record types"
        if not retention_periods:
            errors['retention_periods'] = "Enter details about retention periods"
        if not archival_procedures:
            errors['archival_procedures'] = "Enter details about archival procedures"
        if not retrieval_systems:
            errors['retrieval_systems'] = "Enter details about retrieval systems"

        if not errors:
            answers = task.get('answers', {})
            answers['record_keeping'] = {
                'record_types': record_types,
                'retention_periods': retention_periods,
                'archival_procedures': archival_procedures,
                'retrieval_systems': retrieval_systems
            }
            ApplicationStore.update_task('information_management', {'answers': answers})
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('information_management.check_answers'))
            return redirect(url_for('information_management.check_answers'))
            
    return render_template('assessment/information-management/record-keeping.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/information-management/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('information_management')
    if not task:
        ApplicationStore.update_task('information_management', {'answers': {}})
        task = {'answers': {}}

    if request.method == 'POST':
        ApplicationStore.update_task('information_management', {'completed': True})
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/information-management/check-answers.html',
                         data_collection=task.get('answers', {}).get('data_collection', {}),
                         information_sharing=task.get('answers', {}).get('information_sharing', {}),
                         security_measures=task.get('answers', {}).get('security_measures', {}),
                         privacy_protection=task.get('answers', {}).get('privacy_protection', {}),
                         record_keeping=task.get('answers', {}).get('record_keeping', {}))
