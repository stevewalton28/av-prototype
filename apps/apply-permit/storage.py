from enum import Enum
from typing import Dict, List, Optional
from flask import session
from dataclasses import dataclass, asdict
from datetime import datetime

class TaskStatus(Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class ApplicationStatus(Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    READY_TO_SUBMIT = "ready_to_submit"
    SUBMITTED = "submitted"

@dataclass
class Task:
    id: str
    name: str
    status: TaskStatus
    url: str
    mandatory: bool
    answers: Dict = None
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'status': self.status.value,
            'url': self.url,
            'mandatory': self.mandatory,
            'answers': self.answers or {}
        }

@dataclass
class Application:
    id: str
    model: str
    model_year: Optional[str]
    vehicle_type: Optional[str]
    automation_level: Optional[str]
    variants: List[str]
    created_at: datetime
    updated_at: datetime
    tasks: Dict[str, Task]
    status: ApplicationStatus
    
    def to_dict(self):
        return {
            'id': self.id,
            'model': self.model,
            'model_year': self.model_year,
            'vehicle_type': self.vehicle_type,
            'automation_level': self.automation_level,
            'variants': self.variants,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'tasks': {k: v.to_dict() for k, v in self.tasks.items()},
            'status': self.status.value
        }

class ApplicationStore:
    @staticmethod
    def _init_session():
        if 'applications' not in session:
            session['applications'] = {}
        if 'current_application_id' not in session:
            session['current_application_id'] = None

    @staticmethod
    def create_application(model: str, vehicle_type: str = None, automation_level: str = None, variants: List[str] = None, model_year: str = None) -> Application:
        ApplicationStore._init_session()
        
        app_id = str(len(session['applications']) + 1)  # Simple ID generation
        now = datetime.utcnow()
        
        # Initialize tasks
        tasks = {
            'technical_documentation': Task(
                id='technical_documentation',
                name='Technical Documentation',
                status=TaskStatus.NOT_STARTED,
                url='/assessment/technical-documentation',
                mandatory=True,
                answers={}
            ),
            'automation_features': Task(
                id='automation_features',
                name='Automation Features',
                status=TaskStatus.NOT_STARTED,
                url='/assessment/automation-features',
                mandatory=True,
                answers={}
            ),
            'automated_vehicle_testing': Task(
                id='automated_vehicle_testing',
                name='Automated Vehicle Testing',
                status=TaskStatus.NOT_STARTED,
                url='/assessment/automated-vehicle-testing',
                mandatory=True,
                answers={}
            )
        }
        
        application = Application(
            id=app_id,
            model=model,
            model_year=model_year,
            vehicle_type=vehicle_type,
            automation_level=automation_level,
            variants=variants or [],
            created_at=now,
            updated_at=now,
            tasks=tasks,
            status=ApplicationStatus.NOT_STARTED
        )
        
        session['applications'][app_id] = application.to_dict()
        session['current_application_id'] = app_id
        session.modified = True
        
        return application

    @staticmethod
    def get_current_application() -> Optional[Application]:
        ApplicationStore._init_session()
        app_id = session.get('current_application_id')
        if not app_id:
            return None
            
        app_dict = session['applications'].get(app_id)
        if not app_dict:
            return None
            
        return ApplicationStore._dict_to_application(app_dict)

    @staticmethod
    def get_application(app_id: str) -> Optional[Application]:
        ApplicationStore._init_session()
        app_dict = session['applications'].get(app_id)
        if not app_dict:
            return None
            
        return ApplicationStore._dict_to_application(app_dict)

    @staticmethod
    def get_all_applications() -> List[Application]:
        ApplicationStore._init_session()
        return [ApplicationStore._dict_to_application(app_dict) 
                for app_dict in session['applications'].values()]

    @staticmethod
    def update_task(task_id: str, answers: Dict = None):
        ApplicationStore._init_session()
        app_id = session.get('current_application_id')
        if not app_id:
            return
        
        app_dict = session['applications'][app_id]
        if task_id in app_dict['tasks']:
            app_dict['tasks'][task_id]['answers'] = answers
            app_dict['tasks'][task_id]['status'] = TaskStatus.COMPLETED.value
            session.modified = True

    @staticmethod
    def submit_application():
        """Submit the current application."""
        ApplicationStore._init_session()
        app_id = session.get('current_application_id')
        if not app_id:
            return
        
        app_dict = session['applications'][app_id]
        app_dict['status'] = ApplicationStatus.SUBMITTED.value
        app_dict['updated_at'] = datetime.utcnow().isoformat()
        session.modified = True

    @staticmethod
    def update_model_details(details: Dict):
        """Update model details for the current application."""
        ApplicationStore._init_session()
        app_id = session.get('current_application_id')
        if not app_id:
            return
        
        app_dict = session['applications'][app_id]
        app_dict['model'] = details.get('model_name', '')
        app_dict['model_year'] = details.get('model_year', '')
        app_dict['variants'] = details.get('variants', [])
        app_dict['automation_level'] = details.get('automation_level', '')
        app_dict['vehicle_type'] = details.get('vehicle_type', '')
        app_dict['updated_at'] = datetime.utcnow().isoformat()
        app_dict['status'] = ApplicationStatus.NOT_STARTED.value
        session.modified = True

    @staticmethod
    def _dict_to_application(app_dict: Dict) -> Application:
        tasks = {}
        for task_id, task_dict in app_dict['tasks'].items():
            tasks[task_id] = Task(
                id=task_dict['id'],
                name=task_dict['name'],
                status=TaskStatus(task_dict['status']),
                url=task_dict['url'],
                mandatory=task_dict['mandatory'],
                answers=task_dict.get('answers', {})
            )
            
        return Application(
            id=app_dict['id'],
            model=app_dict['model'],
            model_year=app_dict.get('model_year'),
            vehicle_type=app_dict.get('vehicle_type'),
            automation_level=app_dict.get('automation_level'),
            variants=app_dict['variants'],
            created_at=datetime.fromisoformat(app_dict['created_at']),
            updated_at=datetime.fromisoformat(app_dict['updated_at']),
            tasks=tasks,
            status=ApplicationStatus(app_dict['status'])
        )
