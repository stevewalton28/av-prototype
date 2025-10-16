"""Blueprint registration for the application."""

from flask import Flask

def register_blueprints(app: Flask):
    """Register all blueprints with the application."""
    from routes.account import bp as account_bp
    from routes.application import bp as application_bp
    from routes.assessment import bp as assessment_bp
    from routes.automated_vehicle_testing import bp as automated_vehicle_testing_bp
    from routes.automation_features import bp as automation_features_bp
    from routes.change_management import bp as change_management_bp
    from routes.data_management import bp as data_management_bp
    from routes.information_management import bp as information_management_bp
    from routes.integration_points import bp as integration_points_bp
    from routes.operational_procedures import bp as operational_procedures_bp
    from routes.operator_safety_management import bp as operator_safety_management_bp
    from routes.organisational_capability import bp as organisational_capability_bp
    from routes.safety_case import bp as safety_case_bp
    from routes.safety_management import bp as safety_management_bp
    from routes.technical_documentation import bp as technical_documentation_bp
    from routes.test_results_analysis import bp as test_results_analysis_bp
    from routes.transition_management import bp as transition_management_bp
    from routes.update_management import bp as update_management_bp

    blueprints = [
        account_bp,
        application_bp,
        assessment_bp,
        automated_vehicle_testing_bp,
        automation_features_bp,
        change_management_bp,
        data_management_bp,
        information_management_bp,
        integration_points_bp,
        operational_procedures_bp,
        operator_safety_management_bp,
        organisational_capability_bp,
        safety_case_bp,
        safety_management_bp,
        technical_documentation_bp,
        test_results_analysis_bp,
        transition_management_bp,
        update_management_bp
    ]

    for blueprint in blueprints:
        app.register_blueprint(blueprint)
