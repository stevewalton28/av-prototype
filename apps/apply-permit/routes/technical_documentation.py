"""Routes for technical documentation section."""

from flask import Blueprint, render_template, request, redirect, url_for, current_app, flash
from werkzeug.utils import secure_filename
from storage import ApplicationStore
from utils import allowed_file, file_too_large, save_uploaded_file
import os, logging
from datetime import datetime

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s')

bp = Blueprint('technical_documentation', __name__)

@bp.route('/assessment/technical-documentation')
def technical_documentation_start():
    """Start page for technical documentation section."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
        
    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/technical-documentation/technical-documentation.html')

@bp.route('/assessment/technical-documentation/architecture', methods=['GET', 'POST'])
def architecture():
    """Handle system architecture documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    errors = {}
    data = task.answers.get('architecture', {})
    
    if request.method == 'POST':
        architecture_description = request.form.get('architecture_description')
        
        if not architecture_description:
            errors['architecture_description'] = "Enter your system architecture description"
            
        if 'architecture_document' in request.files:
            file = request.files['architecture_document']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['architecture_document'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['architecture_document'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    data['documentation_filename'] = filename

        if not errors:
            data['architecture_description'] = architecture_description
            ApplicationStore.update_task('technical_documentation', data)
            return redirect(url_for('technical_documentation.hardware'))
            
    return render_template('assessment/technical-documentation/architecture.html',
                         data=data,
                         errors=errors)

@bp.route('/assessment/technical-documentation/hardware', methods=['GET', 'POST'])
def hardware():
    """Handle hardware documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('hardware', {})
    errors = {}
    
    if request.method == 'POST':
        sensor_list = request.form.get('sensor_list')
        processor_details = request.form.get('processor_details')
        
        if not sensor_list:
            errors['sensor_list'] = "Enter the sensor list"
        if not processor_details:
            errors['processor_details'] = "Enter the processor details"

        if not errors:
            # Get existing task data
            task_data = task.answers
            # Update hardware section
            task_data['hardware'] = {
                'sensor_list': sensor_list,
                'processor_details': processor_details
            }
            ApplicationStore.update_task('technical_documentation', task_data)
            logger.info('Redirecting to ' + url_for('technical_documentation.software'))
            return redirect(url_for('technical_documentation.software'))
            
    return render_template('assessment/technical-documentation/hardware-components-and-specifications.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/technical-documentation/software', methods=['GET', 'POST'])
def software():
    """Handle software documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('software', {})
    errors = {}
    
    if request.method == 'POST':
        version_control = request.form.get('version_control')
        current_version = request.form.get('current_version')
        update_process = request.form.get('update_process')
        
        if not version_control:
            errors['version_control'] = "Enter how you manage software versions"
        if not current_version:
            errors['current_version'] = "Enter the current software version"
        if not update_process:
            errors['update_process'] = "Enter the update process"

        if not errors:
            # Get existing task data
            task_data = task.answers
            # Update software section
            task_data['software'] = {
                'version_control': version_control,
                'current_version': current_version,
                'update_process': update_process
            }
            ApplicationStore.update_task('technical_documentation', task_data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('technical_documentation.check_answers'))
            logger.info('Redirecting to ' + url_for('technical_documentation.integration'))
            return redirect(url_for('technical_documentation.integration'))
            
    return render_template('assessment/technical-documentation/software-version-control-and-management.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/technical-documentation/integration', methods=['GET', 'POST'])
def integration():
    """Handle system integration documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('integration', {})
    errors = {}
    
    if request.method == 'POST':
        integration_approach = request.form.get('integration_approach')
        testing_results = None
        interfaces = request.form.get('interfaces')
        interface_security = request.form.get('interface_security')
        
        if not integration_approach:
            errors['integration_approach'] = "Enter how system components are integrated"
        if not interfaces:
            errors['interfaces'] = "Select which external interfaces the system has"
        if not interface_security:
            errors['interface_security'] = "Enter the interface security measures"

        # Handle file upload if present
        if 'testing_results' in request.files:
            file = request.files['testing_results']
            if file and file.filename:
                if not allowed_file(file.filename):
                    errors['testing_results'] = "File must be a PDF, DOC, DOCX, or ODT"
                elif file_too_large(file):
                    errors['testing_results'] = "File must be smaller than 10MB"
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    testing_results = filename

        if not errors:
            # Get existing task data
            task_data = task.answers
            # Update integration section
            task_data['integration'] = {
                'integration_approach': integration_approach,
                'testing_results': testing_results,
                'interfaces': interfaces,
                'interface_security': interface_security
            }
            ApplicationStore.update_task('technical_documentation', task_data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('technical_documentation.check_answers'))
            logger.info('Redirecting to ' + url_for('technical_documentation.type_approval'))
            return redirect(url_for('technical_documentation.type_approval'))
            
    return render_template('assessment/technical-documentation/integration-documentation.html',
                         data=answers,
                         errors=errors)


    """Handle automation features documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('automation_features', {})
    errors = {}
    
    if request.method == 'POST':
        capabilities = request.form.get('capabilities')
        limitations = request.form.get('limitations')
        operational_domain = request.form.get('operational_domain')
        safety_features = request.form.get('safety_features')
        
        if not capabilities:
            errors['capabilities'] = "Enter the automation capabilities"
        if not limitations:
            errors['limitations'] = "Enter the automation limitations"
        if not operational_domain:
            errors['operational_domain'] = "Enter the operational domain"
        if not safety_features:
            errors['safety_features'] = "Enter the safety features"

        if not errors:
            data = {
                'capabilities': capabilities,
                'limitations': limitations,
                'operational_domain': operational_domain,
                'safety_features': safety_features
            }
            ApplicationStore.update_task('technical_documentation', data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('technical_documentation.check_answers'))
            return redirect(url_for('technical_documentation.ongoing_compliance'))
            
    return render_template('assessment/technical-documentation/automation-features.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/technical-documentation/type-approval', methods=['GET', 'POST'])
def type_approval():
    """Handle type approval documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    errors = {}
    data = task.answers.get('type_approval', {})
    
    if request.method == 'POST':
        approval_status = request.form.get('approval_status')
        approval_details = request.form.get('approval_details')
        testing_standards = request.form.get('testing_standards')
        
        if not approval_status:
            errors['approval_status'] = "Select your type approval status"
        if not approval_details:
            errors['approval_details'] = "Enter your type approval details"
        if not testing_standards:
            errors['testing_standards'] = "Enter the testing standards used"
            
        # Get existing task data
        task_data = task.answers
        
        if 'approval_docs' in request.files:
            file = request.files['approval_docs']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['approval_docs'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['approval_docs'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    task_data.setdefault('type_approval', {})['approval_docs_filename'] = filename

        if not errors:
            # Update type_approval section
            task_data.setdefault('type_approval', {}).update({
                'approval_status': approval_status,
                'approval_details': approval_details,
                'testing_standards': testing_standards
            })
            ApplicationStore.update_task('technical_documentation', task_data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('technical_documentation.check_answers'))
            return redirect(url_for('technical_documentation.ongoing_compliance'))
    
    return render_template('assessment/technical-documentation/type-approval-details.html',
                         data=data,
                         errors=errors)

@bp.route('/assessment/technical-documentation/ongoing-compliance', methods=['GET', 'POST'])
def ongoing_compliance():
    """Handle ongoing compliance documentation."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('ongoing_compliance', {})
    errors = {}
    
    if request.method == 'POST':
        monitoring_process = request.form.get('monitoring_process')
        update_frequency = request.form.get('update_frequency')
        incident_reporting = request.form.get('incident_reporting')
        compliance_measures = request.form.get('compliance_measures')
        
        if not monitoring_process:
            errors['monitoring_process'] = "Enter how you monitor compliance"
        if not update_frequency:
            errors['update_frequency'] = "Enter how often updates are performed"
        if not incident_reporting:
            errors['incident_reporting'] = "Enter your incident reporting process"
        if not compliance_measures:
            errors['compliance_measures'] = "Enter what measures ensure ongoing compliance"

        # Get existing task data
        task_data = task.answers
        
        if 'compliance_docs' in request.files:
            file = request.files['compliance_docs']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['compliance_docs'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['compliance_docs'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    task_data.setdefault('ongoing_compliance', {})['compliance_docs_filename'] = filename

        if not errors:
            # Update ongoing_compliance section
            task_data['ongoing_compliance'] = {
                'monitoring_process': monitoring_process,
                'update_frequency': update_frequency,
                'incident_reporting': incident_reporting,
                'compliance_measures': compliance_measures
            }
            ApplicationStore.update_task('technical_documentation', task_data)
            
            return_to = request.args.get('return_to')
            if return_to == 'check_answers':
                return redirect(url_for('technical_documentation.check_answers'))
            return redirect(url_for('technical_documentation.check_answers'))
            
    return render_template('assessment/technical-documentation/ongoing-compliance-details.html',
                         data=answers,
                         errors=errors)

@bp.route('/assessment/technical-documentation/check-your-answers')
def check_answers():
    """Check answers page for technical documentation section."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))
        
    return render_template('assessment/technical-documentation/check-your-answers.html',
                         data=task.answers)

@bp.route('/assessment/technical-documentation/submit', methods=['POST'])
def submit():
    """Handle submission of technical documentation section."""
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('technical_documentation')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Validate that all required sections are complete
    required_sections = ['architecture', 'type_approval', 'ongoing_compliance', 
                        'integration', 'software', 'hardware']
    missing_sections = []
    
    for section in required_sections:
        if section not in task.answers or not task.answers[section]:
            missing_sections.append(section)
    
    if missing_sections:
        flash('Please complete all sections before submitting: ' + ', '.join(missing_sections))
        return redirect(url_for('technical_documentation.check_answers'))

    # Mark the task as complete and store completion timestamp
    task_data = task.answers
    task_data['status'] = 'completed'
    task_data['completed_at'] = datetime.now().isoformat()
    ApplicationStore.update_task('technical_documentation', task_data)

    # Redirect to the task list showing completion
    flash('Technical documentation section completed successfully')
    return redirect(url_for('assessment.task_list'))
