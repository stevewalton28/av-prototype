"""Main application module."""

from flask import Flask, request, Response
from jinja2 import ChoiceLoader, PackageLoader, PrefixLoader
import os
from blueprints import register_blueprints
from functools import wraps

app = Flask(__name__)
app.secret_key = 'dev'  # Replace with secure key in production
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB max file size

def check_auth(username, password):
    """Check if the username and password combination is valid."""
    return username == 'dft_demo' and password == 'showmethedemo'

def authenticate():
    """Send a 401 response that enables basic auth."""
    return Response(
        'Could not verify your access level for that URL.\n'
        'You have to login with proper credentials', 401,
        {'WWW-Authenticate': 'Basic realm="Login Required"'}
    )

def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()
        return f(*args, **kwargs)
    return decorated

# Configure Jinja loader to find govuk-frontend-jinja templates
app.jinja_loader = ChoiceLoader([
    PackageLoader("app"),
    PrefixLoader({"govuk_frontend_jinja": PackageLoader("govuk_frontend_jinja")})
])

# Apply authentication to all routes
@app.before_request
def before_request():
    if request.endpoint != 'static':  # Don't require auth for static files
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()

# Register all blueprints
register_blueprints(app)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 7028))
    app.run(host='0.0.0.0', port=port)