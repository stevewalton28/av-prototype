from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename
from storage import ApplicationStore, TaskStatus
import os
import uuid

bp = Blueprint('automation_features', __name__)

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def file_too_large(file):
    file.seek(0, 2)  # Seek to end of file
    size = file.tell()  # Get current position (file size)
    file.seek(0)  # Reset file position
    return size > 10 * 1024 * 1024  # 10MB limit

@bp.route('/assessment/automation-features')
def automation_features_start():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automation_features')
    if not task:
        return redirect(url_for('assessment.task_list'))

    return render_template('assessment/automation-features/automation-features.html')

@bp.route('/assessment/automation-features/feature-identification', methods=['GET', 'POST'])
def feature_identification():
    """Handle the feature identification page."""
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automation_features')
    if not task:
        return redirect(url_for('assessment.task_list'))

    features = task.answers.get('features', [])
    editing_feature = None

    if request.method == 'POST':
        if 'remove' in request.form:
            feature_id = request.form['remove']
            features = [f for f in features if str(f.get('id')) != feature_id]
            ApplicationStore.update_task('automation_features', {'features': features})
            return redirect(url_for('automation_features.feature_identification'))

        if 'change' in request.form:
            feature_id = request.form['change']
            editing_feature = next((f for f in features if str(f.get('id')) == feature_id), None)
            if editing_feature:
                session['editing_feature'] = editing_feature
                session['current_feature'] = editing_feature
                return redirect(url_for('automation_features.add_feature', step='identification'))

        if 'add_another' in request.form:
            session['current_feature'] = {}
            session['editing_feature'] = None
            return redirect(url_for('automation_features.add_feature', step='identification'))

        if 'continue' in request.form:
            if not features:
                errors['features'] = "You must add at least one automated driving feature"
            else:
                task.status = TaskStatus.COMPLETED
                ApplicationStore.update_task('automation_features', task.answers)
                return redirect(url_for('assessment.task_list'))

    return render_template('assessment/automation-features/feature-identification-and-specifications.html',
                         features=features,
                         errors=errors)

@bp.route('/assessment/automation-features/add-feature', methods=['GET', 'POST'])
def add_feature():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automation_features')
    if not task:
        return redirect(url_for('assessment.task_list'))

    # Get existing answers or initialize
    answers = task.answers.get('features', [])
    if not answers:
        answers = []

    errors = {}
    editing_feature = session.get('editing_feature', None)
    current_step = request.args.get('step', 'identification')
    
    if request.method == 'POST':
        if current_step == 'identification':
            # Collect basic feature info
            feature = {
                'id': str(uuid.uuid4()) if not editing_feature else editing_feature['id'],
                'name': request.form.get('name'),
                'version': request.form.get('version'),
                'primary_function': request.form.get('primary_function'),
                'automation_level': request.form.get('automation_level')
            }
            
            # Validate fields
            if not feature['name']:
                errors['name'] = 'Enter the feature name'
            if not feature['version']:
                errors['version'] = 'Enter the feature version'
            if not feature['primary_function']:
                errors['primary_function'] = 'Enter the primary function'
            if not feature['automation_level']:
                errors['automation_level'] = 'Select the automation level'
                
            if not errors:
                session['current_feature'] = feature
                return redirect(url_for('automation_features.add_feature', step='activation'))
                
        elif current_step == 'activation':
            feature = session.get('current_feature')
            if not feature:
                return redirect(url_for('automation_features.add_feature'))
                
            feature['activation'] = {
                'method': request.form.get('activation_method'),
                'conditions': request.form.get('activation_conditions')
            }
            
            if not feature['activation']['method']:
                errors['activation_method'] = 'Enter how the feature is activated'
            if not feature['activation']['conditions']:
                errors['activation_conditions'] = 'Enter the conditions that must be met'
                
            if not errors:
                session['current_feature'] = feature
                return redirect(url_for('automation_features.add_feature', step='transitions'))
                
        elif current_step == 'transitions':
            feature = session.get('current_feature')
            if not feature:
                return redirect(url_for('automation_features.add_feature'))
                
            feature['transitions'] = {
                'driver_actions': request.form.get('driver_actions'),
                'system_actions': request.form.get('system_actions')
            }
            
            if not feature['transitions']['driver_actions']:
                errors['driver_actions'] = 'Enter the driver actions'
            if not feature['transitions']['system_actions']:
                errors['system_actions'] = 'Enter the system actions'
                
            if not errors:
                session['current_feature'] = feature
                return redirect(url_for('automation_features.add_feature', step='interface'))
                
        elif current_step == 'interface':
            feature = session.get('current_feature')
            if not feature:
                return redirect(url_for('automation_features.add_feature'))
                
            feature['interface'] = {
                'user_interface': request.form.get('user_interface')
            }
            
            if not feature['interface']['user_interface']:
                errors['user_interface'] = 'Enter the user interface details'
                
            # Handle file upload
            if 'interface_design' in request.files:
                file = request.files['interface_design']
                if file and file.filename:
                    if allowed_file(file.filename, {'pdf', 'doc', 'docx'}) and not file_too_large(file):
                        filename = secure_filename(file.filename)
                        file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                        feature['interface']['design_doc'] = filename
                    else:
                        errors['interface_design'] = 'Invalid file type or size too large'
                        
            if not errors:
                session['current_feature'] = feature
                return redirect(url_for('automation_features.add_feature', step='domain'))
                
        elif current_step == 'domain':
            feature = session.get('current_feature')
            if not feature:
                return redirect(url_for('automation_features.add_feature'))
                
            feature['domain'] = {
                'operational_domain': request.form.get('operational_domain'),
                'domain_monitoring': request.form.get('domain_monitoring')
            }
            
            if not feature['domain']['operational_domain']:
                errors['operational_domain'] = 'Enter the operational domain details'
            if not feature['domain']['domain_monitoring']:
                errors['domain_monitoring'] = 'Enter the domain monitoring details'
                
            if not errors:
                session['current_feature'] = feature
                return redirect(url_for('automation_features.add_feature', step='limitations'))
                
        elif current_step == 'limitations':
            feature = session.get('current_feature')
            if not feature:
                return redirect(url_for('automation_features.add_feature'))
                
            feature['limitations'] = {
                'system_limitations': request.form.get('system_limitations'),
                'limitation_handling': request.form.get('limitation_handling')
            }
            
            if not feature['limitations']['system_limitations']:
                errors['system_limitations'] = 'Enter the system limitations'
            if not feature['limitations']['limitation_handling']:
                errors['limitation_handling'] = 'Enter how limitations are handled'
                
            if not errors:
                # Save the completed feature
                if editing_feature:
                    # Update existing feature
                    for i, f in enumerate(answers):
                        if f['id'] == feature['id']:
                            answers[i] = feature
                            break
                else:
                    # Add new feature
                    answers.append(feature)
                    
                task.answers['features'] = answers
                ApplicationStore.update_task('automation_features', task.answers)
                session.pop('current_feature', None)
                session.pop('editing_feature', None)
                return redirect(url_for('automation_features.feature_identification'))

    # Handle GET requests - show appropriate template based on step
    feature = session.get('current_feature', editing_feature or {})
    template_map = {
        'identification': 'add-feature.html',  # Our new template for basic feature info
        'activation': 'feature-activation-details.html',
        'transitions': 'feature-transitions.html',
        'interface': 'interface-specifications.html',
        'domain': 'operating-domain-definitions.html',
        'limitations': 'system-limitations-documentation.html'
    }
    
    template = template_map.get(current_step, 'add-feature.html')
    return render_template(f'assessment/automation-features/{template}',
                         feature=feature,
                         data=feature.get(current_step, {}),
                         errors=errors)

@bp.route('/assessment/automation-features/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automation_features')
    if not task:
        return redirect(url_for('assessment.task_list'))

    answers = task.answers.get('features', [])
    if not answers:
        return redirect(url_for('automation_features.feature_identification'))

    if request.method == 'POST':
        if 'confirm' in request.form:
            task.status = TaskStatus.COMPLETED
            ApplicationStore.update_task('automation_features', task.answers)
            return redirect(url_for('assessment.task_list'))

    return render_template('assessment/automation-features/check-answers.html',
                         features=answers,
                         errors={})

@bp.route('/assessment/automation-features/submit', methods=['POST'])
def automation_features_submit():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    task = application.tasks.get('automation_features')
    if not task:
        return redirect(url_for('assessment.task_list'))

    task.status = TaskStatus.COMPLETED
    ApplicationStore.update_task('automation_features', task.answers)
    
    return redirect(url_for('assessment.task_list'))
