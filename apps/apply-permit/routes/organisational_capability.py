from flask import Blueprint, render_template, request, redirect, url_for
from storage import ApplicationStore

bp = Blueprint('organisational_capability', __name__)

@bp.route('/organisational-capability/start')
def start():
    return render_template('assessment/organisational-capability/start.html')

@bp.route('/organisational-capability/company-structure', methods=['GET', 'POST'])
def company_structure():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('company_structure')
    if not task:
        ApplicationStore.update_task('company_structure', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'legal_structure': request.form.get('legal_structure', ''),
            'management_team': request.form.get('management_team', ''),
            'key_departments': request.form.get('key_departments', ''),
            'governance_framework': request.form.get('governance_framework', '')
        }
        
        if not data['legal_structure']:
            errors['legal_structure'] = "Enter details about your company's legal structure"
        if not data['management_team']:
            errors['management_team'] = "Enter details about your management team"
        if not data['key_departments']:
            errors['key_departments'] = "Enter details about key departments"
        if not data['governance_framework']:
            errors['governance_framework'] = "Enter details about your governance framework"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('company_structure', {'answers': answers})
            return redirect(url_for('organisational_capability.financial_standing'))
            
    return render_template('assessment/organisational-capability/company-structure.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/organisational-capability/financial-standing', methods=['GET', 'POST'])
def financial_standing():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('financial_standing')
    if not task:
        ApplicationStore.update_task('financial_standing', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'financial_resources': request.form.get('financial_resources', ''),
            'funding_sources': request.form.get('funding_sources', ''),
            'insurance_coverage': request.form.get('insurance_coverage', ''),
            'financial_projections': request.form.get('financial_projections', '')
        }
        
        if not data['financial_resources']:
            errors['financial_resources'] = "Enter details about your financial resources"
        if not data['funding_sources']:
            errors['funding_sources'] = "Enter details about your funding sources"
        if not data['insurance_coverage']:
            errors['insurance_coverage'] = "Enter details about insurance coverage"
        if not data['financial_projections']:
            errors['financial_projections'] = "Enter details about financial projections"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('financial_standing', {'answers': answers})
            return redirect(url_for('organisational_capability.previous_experience'))
            
    return render_template('assessment/organisational-capability/financial-standing.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/organisational-capability/previous-experience', methods=['GET', 'POST'])
def previous_experience():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('previous_experience')
    if not task:
        ApplicationStore.update_task('previous_experience', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'av_experience': request.form.get('av_experience', ''),
            'project_history': request.form.get('project_history', ''),
            'safety_record': request.form.get('safety_record', ''),
            'lessons_learned': request.form.get('lessons_learned', '')
        }
        
        if not data['av_experience']:
            errors['av_experience'] = "Enter details about your automated vehicle experience"
        if not data['project_history']:
            errors['project_history'] = "Enter details about your project history"
        if not data['safety_record']:
            errors['safety_record'] = "Enter details about your safety record"
        if not data['lessons_learned']:
            errors['lessons_learned'] = "Enter details about lessons learned"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('previous_experience', {'answers': answers})
            return redirect(url_for('organisational_capability.quality_management'))
            
    return render_template('assessment/organisational-capability/previous-experience.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/organisational-capability/quality-management', methods=['GET', 'POST'])
def quality_management():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('quality_management')
    if not task:
        ApplicationStore.update_task('quality_management', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'quality_system': request.form.get('quality_system', ''),
            'certification_status': request.form.get('certification_status', ''),
            'audit_processes': request.form.get('audit_processes', ''),
            'continuous_improvement': request.form.get('continuous_improvement', '')
        }
        
        if not data['quality_system']:
            errors['quality_system'] = "Enter details about your quality management system"
        if not data['certification_status']:
            errors['certification_status'] = "Enter details about certification status"
        if not data['audit_processes']:
            errors['audit_processes'] = "Enter details about audit processes"
        if not data['continuous_improvement']:
            errors['continuous_improvement'] = "Enter details about continuous improvement"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('quality_management', {'answers': answers})
            return redirect(url_for('organisational_capability.staff_qualifications'))
            
    return render_template('assessment/organisational-capability/quality-management.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/organisational-capability/staff-qualifications', methods=['GET', 'POST'])
def staff_qualifications():
    errors = {}
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    # Initialize the task if it doesn't exist
    task = application.tasks.get('staff_qualifications')
    if not task:
        ApplicationStore.update_task('staff_qualifications', {'answers': {}})
        task = {'answers': {}}
    
    if request.method == 'POST':
        data = {
            'key_personnel': request.form.get('key_personnel', ''),
            'qualification_requirements': request.form.get('qualification_requirements', ''),
            'training_programs': request.form.get('training_programs', ''),
            'skills_matrix': request.form.get('skills_matrix', '')
        }
        
        if not data['key_personnel']:
            errors['key_personnel'] = "Enter details about key personnel qualifications"
        if not data['qualification_requirements']:
            errors['qualification_requirements'] = "Enter details about qualification requirements"
        if not data['training_programs']:
            errors['training_programs'] = "Enter details about training programs"
        if not data['skills_matrix']:
            errors['skills_matrix'] = "Enter details about your skills matrix"

        if not errors:
            answers = task.get('answers', {})
            answers.update(data)
            ApplicationStore.update_task('staff_qualifications', {'answers': answers})
            return redirect(url_for('organisational_capability.check_answers'))
            
    return render_template('assessment/organisational-capability/staff-qualifications.html',
                         data=task.get('answers', {}),
                         errors=errors)

@bp.route('/organisational-capability/check-answers', methods=['GET', 'POST'])
def check_answers():
    application = ApplicationStore.get_current_application()
    if not application:
        return redirect(url_for('application.start'))

    if request.method == 'POST':
        ApplicationStore.update_task('organisational_capability', {'completed': True})
        return redirect(url_for('assessment.task_list'))
    
    return render_template('assessment/organisational-capability/check-answers.html',
                         company_structure=application.tasks.get('company_structure', {}).get('answers', {}),
                         financial_standing=application.tasks.get('financial_standing', {}).get('answers', {}),
                         previous_experience=application.tasks.get('previous_experience', {}).get('answers', {}),
                         quality_management=application.tasks.get('quality_management', {}).get('answers', {}),
                         staff_qualifications=application.tasks.get('staff_qualifications', {}).get('answers', {}))
