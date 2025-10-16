from flask import Blueprint, render_template, request, redirect, url_for, current_app
from werkzeug.utils import secure_filename
from storage import ApplicationStore
import os

bp = Blueprint('update_management', __name__)

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def file_too_large(file):
    file.seek(0, 2)  # Seek to end of file
    size = file.tell()  # Get current position (file size)
    file.seek(0)  # Reset file position
    return size > 10 * 1024 * 1024  # 10MB limit

@bp.route('/assessment/update-management')
def start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
        
    return render_template('assessment/updates/start.html')

@bp.route('/assessment/update-management/procedures', methods=['GET', 'POST'])
def procedures():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('update_management_procedures')
    if not task:
        ApplicationStore.update_task('update_management_procedures', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'update_process': request.form.get('update_process'),
            'version_control': request.form.get('version_control')
        }
        
        # Validate required fields
        if not data['update_process']:
            errors['update_process'] = 'Enter your software update process'
        if not data['version_control']:
            errors['version_control'] = 'Enter your version control process'
        
        # Handle file upload
        if 'update_documentation' in request.files:
            file = request.files['update_documentation']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['update_documentation'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['update_documentation'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    data['update_documentation_file'] = filename
        
        if errors:
            return render_template('assessment/updates/procedures.html', errors=errors, data=data)
        
        ApplicationStore.update_task('update_management_procedures', {'answers': data})
        
        return redirect(url_for('update_management.rollback'))
    
    return render_template('assessment/updates/procedures.html', errors=errors, data=data)

@bp.route('/assessment/update-management/rollback', methods=['GET', 'POST'])
def rollback():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('update_management_rollback')
    if not task:
        ApplicationStore.update_task('update_management_rollback', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'rollback_process': request.form.get('rollback_process'),
            'testing_results': request.form.get('testing_results')
        }
        
        # Validate required fields
        if not data['rollback_process']:
            errors['rollback_process'] = 'Enter your rollback process'
        if not data['testing_results']:
            errors['testing_results'] = 'Enter your testing results'
        
        # Handle file upload
        if 'rollback_documentation' in request.files:
            file = request.files['rollback_documentation']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['rollback_documentation'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['rollback_documentation'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    data['rollback_documentation_file'] = filename

        if errors:
            return render_template('assessment/updates/rollback.html', errors=errors, data=data)
        
        ApplicationStore.update_task('update_management_rollback', {'answers': data})
        
        return redirect(url_for('update_management.security'))
    
    return render_template('assessment/updates/rollback.html', errors=errors, data=data)

@bp.route('/assessment/update-management/security', methods=['GET', 'POST'])
def security():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('update_management_security')
    if not task:
        ApplicationStore.update_task('update_management_security', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'security_process': request.form.get('security_process'),
            'patch_management': request.form.get('patch_management')
        }
        
        # Validate required fields
        if not data['security_process']:
            errors['security_process'] = 'Enter your security process'
        if not data['patch_management']:
            errors['patch_management'] = 'Enter your patch management process'
        
        # Handle file upload
        if 'security_documentation' in request.files:
            file = request.files['security_documentation']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['security_documentation'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['security_documentation'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    data['security_documentation_file'] = filename

        if errors:
            return render_template('assessment/updates/security.html', errors=errors, data=data)
        
        ApplicationStore.update_task('update_management_security', {'answers': data})
        
        return redirect(url_for('update_management.configuration'))
    
    return render_template('assessment/updates/security.html', errors=errors, data=data)

@bp.route('/assessment/update-management/configuration', methods=['GET', 'POST'])
def configuration():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Initialize the task if it doesn't exist
    task = application.tasks.get('update_management_configuration')
    if not task:
        ApplicationStore.update_task('update_management_configuration', {'answers': {}})
        task = {'answers': {}}
    
    errors = {}
    data = task.get('answers', {})
    
    if request.method == 'POST':
        data = {
            'configuration_process': request.form.get('configuration_process'),
            'version_tracking': request.form.get('version_tracking')
        }
        
        # Validate required fields
        if not data['configuration_process']:
            errors['configuration_process'] = 'Enter your configuration management process'
        if not data['version_tracking']:
            errors['version_tracking'] = 'Enter your version tracking process'
        
        # Handle file upload
        if 'configuration_documentation' in request.files:
            file = request.files['configuration_documentation']
            if file.filename:
                if not allowed_file(file.filename, {'pdf', 'doc', 'docx', 'odt'}):
                    errors['configuration_documentation'] = 'File must be a PDF, DOC, DOCX, or ODT'
                elif file_too_large(file):
                    errors['configuration_documentation'] = 'File must be smaller than 10MB'
                else:
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                    data['configuration_documentation_file'] = filename

        if errors:
            return render_template('assessment/updates/configuration.html', errors=errors, data=data)
        
        ApplicationStore.update_task('update_management_configuration', {'answers': data})
        
        return redirect(url_for('update_management.check_answers'))
    
    return render_template('assessment/updates/configuration.html', errors=errors, data=data)

@bp.route('/assessment/update-management/check-answers')
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))
    
    # Get tasks or initialize empty dicts if not found
    procedures_task = application.tasks.get('update_management_procedures', {'answers': {}})
    rollback_task = application.tasks.get('update_management_rollback', {'answers': {}})
    security_task = application.tasks.get('update_management_security', {'answers': {}})
    configuration_task = application.tasks.get('update_management_configuration', {'answers': {}})
    
    data = {
        'procedures': procedures_task.get('answers', {}),
        'rollback': rollback_task.get('answers', {}),
        'security': security_task.get('answers', {}),
        'configuration': configuration_task.get('answers', {})
    }
    
    return render_template('assessment/updates/check_answers.html', data=data)

@bp.route('/assessment/update-management/submit', methods=['POST'])
def submit():
    # Save all the update management data
    ApplicationStore.update_task('update_management', {'completed': True})
    
    # Redirect to the task list
    return redirect(url_for('assessment.task_list'))
