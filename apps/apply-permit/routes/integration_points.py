from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from storage import ApplicationStore, TaskStatus

bp = Blueprint('integration_points', __name__)

@bp.route('/assessment/integration-points')
def integration_points_start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))
    return render_template('assessment/integration-points/integration-points.html')

# Emergency Services Routes
@bp.route('/assessment/integration-points/incident-response', methods=['GET', 'POST'])
def incident_response():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('incident_response', {})
    errors = {}

    if request.method == 'POST':
        response_protocols = request.form.get('response_protocols')
        communication_channels = request.form.get('communication_channels')
        coordination_procedures = request.form.get('coordination_procedures')

        if not response_protocols:
            errors['response_protocols'] = "Enter details about response protocols"
        if not communication_channels:
            errors['communication_channels'] = "Enter details about communication channels"
        if not coordination_procedures:
            errors['coordination_procedures'] = "Enter details about coordination procedures"

        if not errors:
            data = {
                'response_protocols': response_protocols,
                'communication_channels': communication_channels,
                'coordination_procedures': coordination_procedures
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.information_sharing'))

    return render_template('assessment/integration-points/incident-response.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/information-sharing', methods=['GET', 'POST'])
def information_sharing():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('information_sharing', {})
    errors = {}

    if request.method == 'POST':
        data_types = request.form.get('data_types')
        sharing_methods = request.form.get('sharing_methods')
        security_measures = request.form.get('security_measures')

        if not data_types:
            errors['data_types'] = "Enter details about data types"
        if not sharing_methods:
            errors['sharing_methods'] = "Enter details about sharing methods"
        if not security_measures:
            errors['security_measures'] = "Enter details about security measures"

        if not errors:
            data = {
                'data_types': data_types,
                'sharing_methods': sharing_methods,
                'security_measures': security_measures
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.access_procedures'))

    return render_template('assessment/integration-points/information-sharing.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/access-procedures', methods=['GET', 'POST'])
def access_procedures():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('access_procedures', {})
    errors = {}

    if request.method == 'POST':
        access_protocols = request.form.get('access_protocols')
        authentication_methods = request.form.get('authentication_methods')
        authorization_levels = request.form.get('authorization_levels')

        if not access_protocols:
            errors['access_protocols'] = "Enter details about access protocols"
        if not authentication_methods:
            errors['authentication_methods'] = "Enter details about authentication methods"
        if not authorization_levels:
            errors['authorization_levels'] = "Enter details about authorization levels"

        if not errors:
            data = {
                'access_protocols': access_protocols,
                'authentication_methods': authentication_methods,
                'authorization_levels': authorization_levels
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.emergency_services_check'))

    return render_template('assessment/integration-points/access-procedures.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/emergency-services-check')
def emergency_services_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/integration-points/emergency-services/check.html',
                         task=task)

# Local Authorities Routes
@bp.route('/assessment/integration-points/operating-area', methods=['GET', 'POST'])
def operating_area():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('operating_area', {})
    errors = {}

    if request.method == 'POST':
        area_boundaries = request.form.get('area_boundaries')
        jurisdiction_details = request.form.get('jurisdiction_details')
        coordination_requirements = request.form.get('coordination_requirements')

        if not area_boundaries:
            errors['area_boundaries'] = "Enter details about area boundaries"
        if not jurisdiction_details:
            errors['jurisdiction_details'] = "Enter details about jurisdiction"
        if not coordination_requirements:
            errors['coordination_requirements'] = "Enter details about coordination requirements"

        if not errors:
            data = {
                'area_boundaries': area_boundaries,
                'jurisdiction_details': jurisdiction_details,
                'coordination_requirements': coordination_requirements
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.local_conditions'))

    return render_template('assessment/integration-points/operating-area.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/local-conditions', methods=['GET', 'POST'])
def local_conditions():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('local_conditions', {})
    errors = {}

    if request.method == 'POST':
        traffic_conditions = request.form.get('traffic_conditions')
        road_restrictions = request.form.get('road_restrictions')
        special_requirements = request.form.get('special_requirements')

        if not traffic_conditions:
            errors['traffic_conditions'] = "Enter details about traffic conditions"
        if not road_restrictions:
            errors['road_restrictions'] = "Enter details about road restrictions"
        if not special_requirements:
            errors['special_requirements'] = "Enter details about special requirements"

        if not errors:
            data = {
                'traffic_conditions': traffic_conditions,
                'road_restrictions': road_restrictions,
                'special_requirements': special_requirements
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.incident_reporting'))

    return render_template('assessment/integration-points/local-conditions.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/incident-reporting', methods=['GET', 'POST'])
def incident_reporting():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('incident_reporting', {})
    errors = {}

    if request.method == 'POST':
        reporting_procedures = request.form.get('reporting_procedures')
        notification_methods = request.form.get('notification_methods')
        follow_up_process = request.form.get('follow_up_process')

        if not reporting_procedures:
            errors['reporting_procedures'] = "Enter details about reporting procedures"
        if not notification_methods:
            errors['notification_methods'] = "Enter details about notification methods"
        if not follow_up_process:
            errors['follow_up_process'] = "Enter details about follow-up process"

        if not errors:
            data = {
                'reporting_procedures': reporting_procedures,
                'notification_methods': notification_methods,
                'follow_up_process': follow_up_process
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.local_authorities_check'))

    return render_template('assessment/integration-points/incident-reporting.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/local-authorities-check')
def local_authorities_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/integration-points/local-authorities/check.html',
                         task=task)

# Public Register Routes
@bp.route('/assessment/integration-points/authorization-status', methods=['GET', 'POST'])
def authorization_status():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('authorization_status', {})
    errors = {}

    if request.method == 'POST':
        status_details = request.form.get('status_details')
        verification_process = request.form.get('verification_process')
        update_procedures = request.form.get('update_procedures')

        if not status_details:
            errors['status_details'] = "Enter details about authorization status"
        if not verification_process:
            errors['verification_process'] = "Enter details about verification process"
        if not update_procedures:
            errors['update_procedures'] = "Enter details about update procedures"

        if not errors:
            data = {
                'status_details': status_details,
                'verification_process': verification_process,
                'update_procedures': update_procedures
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.operating_conditions'))

    return render_template('assessment/integration-points/authorization-status.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/operating-conditions', methods=['GET', 'POST'])
def operating_conditions():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('operating_conditions', {})
    errors = {}

    if request.method == 'POST':
        conditions_list = request.form.get('conditions_list')
        compliance_requirements = request.form.get('compliance_requirements')
        monitoring_process = request.form.get('monitoring_process')

        if not conditions_list:
            errors['conditions_list'] = "Enter details about operating conditions"
        if not compliance_requirements:
            errors['compliance_requirements'] = "Enter details about compliance requirements"
        if not monitoring_process:
            errors['monitoring_process'] = "Enter details about monitoring process"

        if not errors:
            data = {
                'conditions_list': conditions_list,
                'compliance_requirements': compliance_requirements,
                'monitoring_process': monitoring_process
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.public_information'))

    return render_template('assessment/integration-points/operating-conditions.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/public-information', methods=['GET', 'POST'])
def public_information():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('public_information', {})
    errors = {}

    if request.method == 'POST':
        information_types = request.form.get('information_types')
        access_methods = request.form.get('access_methods')
        privacy_considerations = request.form.get('privacy_considerations')

        if not information_types:
            errors['information_types'] = "Enter details about public information types"
        if not access_methods:
            errors['access_methods'] = "Enter details about access methods"
        if not privacy_considerations:
            errors['privacy_considerations'] = "Enter details about privacy considerations"

        if not errors:
            data = {
                'information_types': information_types,
                'access_methods': access_methods,
                'privacy_considerations': privacy_considerations
            }
            ApplicationStore.update_task('integration_points', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('integration_points.check_answers'))
            return redirect(url_for('integration_points.public_register_check'))

    return render_template('assessment/integration-points/public-information.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/integration-points/public-register-check')
def public_register_check():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('start'))

    task = application.tasks.get('integration_points')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/integration-points/public-register/check.html',
                         task=task)
