"""Utility functions for the application."""

import os
from werkzeug.utils import secure_filename
from flask import current_app

def nl2br(value):
    """Convert newlines to <br> tags."""
    if not value:
        return value
    return value.replace('\n', '<br>\n')

def allowed_file(filename, allowed_extensions):
    """Check if a filename has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def file_too_large(file):
    """Check if a file exceeds the maximum allowed size."""
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)
    return size > current_app.config['MAX_CONTENT_LENGTH']

def save_uploaded_file(file, directory=None):
    """Save an uploaded file to the specified directory.
    
    Args:
        file: The uploaded file object
        directory: Optional subdirectory within UPLOAD_FOLDER to save the file
    
    Returns:
        The filename of the saved file
    """
    filename = secure_filename(file.filename)
    if directory:
        save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], directory)
        os.makedirs(save_path, exist_ok=True)
    else:
        save_path = current_app.config['UPLOAD_FOLDER']
    
    file.save(os.path.join(save_path, filename))
    return filename

def get_file_path(filename, directory=None):
    """Get the full path to an uploaded file.
    
    Args:
        filename: The name of the file
        directory: Optional subdirectory within UPLOAD_FOLDER where the file is stored
    
    Returns:
        The full path to the file
    """
    if directory:
        return os.path.join(current_app.config['UPLOAD_FOLDER'], directory, filename)
    return os.path.join(current_app.config['UPLOAD_FOLDER'], filename)

def format_date(date):
    """Format a date object as a string."""
    if not date:
        return ''
    return date.strftime('%d %B %Y')

def parse_date(date_str):
    """Parse a date string into a date object."""
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return None
