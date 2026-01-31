from datetime import datetime
from app import db

class Business(db.Model):
    """
    Negocios según Gaceta Oficial No. 78 de 2024.
    Tipos: MIPYME, Cooperativa, TCP (Trabajador por Cuenta Propia)
    """
    __tablename__ = 'businesses'
    
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # === IDENTIFICACIÓN LEGAL ===
    business_type = db.Column(db.String(20), nullable=False, default='tcp')  # tcp, mipyme, cooperativa
    legal_form = db.Column(db.String(10))  # srl, surl (solo mipyme)
    mipyme_size = db.Column(db.String(20))  # micro, pequena, mediana
    
    name = db.Column(db.String(200), nullable=False)  # Nombre comercial
    legal_name = db.Column(db.String(200))  # Denominación legal
    tax_id = db.Column(db.String(50))  # NIT
    mercantile_registration = db.Column(db.String(50))
    
    description = db.Column(db.Text)
    logo = db.Column(db.String(255))
    
    # === UBICACIÓN ===
    province = db.Column(db.String(100))
    municipality = db.Column(db.String(100))
    address = db.Column(db.String(255))
    country = db.Column(db.String(100), default='Cuba')
    
    # === CONTACTO ===
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    
    # === CONFIGURACIÓN ===
    currency = db.Column(db.String(10), default='CUP')
    timezone = db.Column(db.String(50), default='America/Havana')
    employee_count = db.Column(db.Integer, default=0)
    
    # === ESTADO ===
    legal_status = db.Column(db.String(20), default='active')
    is_active = db.Column(db.Boolean, default=True)
    subscription_status = db.Column(db.String(20), default='trial')
    subscription_start = db.Column(db.DateTime, default=datetime.utcnow)
    subscription_end = db.Column(db.DateTime)
    monthly_fee = db.Column(db.Numeric(10, 2), default=2000.00)
    
    # === AUDITORÍA ===
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # === RELACIONES ===
    owner = db.relationship('User', back_populates='businesses')
    partners = db.relationship('BusinessPartner', back_populates='business', 
                               lazy='dynamic', cascade='all, delete-orphan')
    activities = db.relationship('BusinessActivity', back_populates='business',
                                  lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Business {self.name}>'
    
    @property
    def is_subscription_active(self):
        if not self.is_active:
            return False
        if self.subscription_end and self.subscription_end < datetime.utcnow():
            return False
        return self.subscription_status in ('active', 'trial')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'business_type': self.business_type,
            'province': self.province,
            'is_active': self.is_active,
            'subscription_status': self.subscription_status
        }

class BusinessPartner(db.Model):
    """Socios/Colaboradores del negocio"""
    __tablename__ = 'business_partners'
    
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey('businesses.id'), nullable=False)
    
    name = db.Column(db.String(200), nullable=False)
    ci = db.Column(db.String(20))  # Carné de identidad
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.String(255))
    
    # Tipo de participación
    partner_type = db.Column(db.String(20), default='empleado')  # empleado, socio, externo
    position = db.Column(db.String(100))  # Cargo/posición
    
    # Fechas
    join_date = db.Column(db.Date, default=datetime.utcnow().date)
    leave_date = db.Column(db.Date)
    
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    business = db.relationship('Business', back_populates='partners')
    
    def __repr__(self):
        return f'<BusinessPartner {self.name}>'

class BusinessActivity(db.Model):
    """Actividades económicas del negocio (ONE 2024)"""
    __tablename__ = 'business_activities'
    
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey('businesses.id'), nullable=False)
    
    code = db.Column(db.String(20))  # Código CACEI
    name = db.Column(db.String(500))  # Descripción de la actividad
    category = db.Column(db.String(100))  # Categoría principal
    
    # Clasificación
    is_main = db.Column(db.Boolean, default=False)  # Actividad principal
    is_primary = db.Column(db.Boolean, default=False)  # Actividad primaria (agropecuaria)
    
    # Estado
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    business = db.relationship('Business', back_populates='activities')
    
    def __repr__(self):
        return f'<BusinessActivity {self.code}: {self.name[:30]}>'
