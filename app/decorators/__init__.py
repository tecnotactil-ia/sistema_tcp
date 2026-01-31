from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user
from app.models.user import Role

def login_required(f):
    """Decorator que requiere que el usuario esté logueado"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Por favor inicia sesión para acceder.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator que requiere rol de administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Por favor inicia sesión.', 'warning')
            return redirect(url_for('auth.login'))
        if not current_user.is_admin():
            flash('No tienes permiso para acceder a esta sección.', 'danger')
            return redirect(url_for('business.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(*required_roles):
    """Decorator que requiere uno de los roles especificados"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Por favor inicia sesión.', 'warning')
                return redirect(url_for('auth.login'))
            
            user_roles = current_user.get_role_names() if hasattr(current_user, 'get_role_names') else []
            if not any(role in user_roles for role in required_roles):
                flash('No tienes el rol requerido para esta acción.', 'danger')
                return redirect(url_for('business.dashboard'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def business_owner_required(f):
    """Decorator que requiere ser owner del negocio"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Por favor inicia sesión.', 'warning')
            return redirect(url_for('auth.login'))
        
        # Nota: La verificación de ownership se hace en la ruta
        return f(*args, **kwargs)
    return decorated_function
