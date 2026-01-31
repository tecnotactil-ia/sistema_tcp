from app import create_app, db
from app.models.user import User, Role

app = create_app('development')

if __name__ == '__main__':
    with app.app_context():
        # Crear tablas si no existen
        db.create_all()
        
        # Crear roles por defecto
        roles = ['administrador', 'usuario']
        for role_name in roles:
            if not Role.query.filter_by(name=role_name).first():
                db.session.add(Role(name=role_name))
        db.session.commit()
        
        print("✓ Base de datos inicializada")
        print("✓ Roles creados")
    
    print("\n🚀 Sistema TCP iniciado en http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
