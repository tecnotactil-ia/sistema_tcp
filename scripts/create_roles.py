from app import app, db
from app.models.user import User, Role

with app.app_context():
    # Crear roles por defecto
    roles = [
        Role(name='administrador', description='Administrador del sistema'),
        Role(name='usuario', description='Usuario regular'),
    ]
    
    for role in roles:
        if not Role.query.filter_by(name=role.name).first():
            db.session.add(role)
    
    db.session.commit()
    print("Roles created successfully!")
