from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, SubmitField, IntegerField
from wtforms.validators import DataRequired, Length, Optional
from app.models.business import Business, BusinessPartner, BusinessActivity
from app.models.user import Role
from app import db

business_bp = Blueprint('business', __name__, url_prefix='/business')

# === FORMULARIOS ===

class BusinessForm(FlaskForm):
    name = StringField('Nombre Comercial', validators=[DataRequired(), Length(max=200)])
    business_type = SelectField('Tipo de Actor Económico', 
        choices=[('tcp', 'TCP - Trabajador por Cuenta Propia'),
                 ('mipyme', 'MIPYME'),
                 ('cooperativa', 'Cooperativa')],
        validators=[DataRequired()])
    legal_form = SelectField('Forma Jurídica', 
        choices=[('', 'No aplica'),
                 ('srl', 'SRL - Sociedad de Responsabilidad Limitada'),
                 ('surl', 'SURL - Sociedad Unipersonal')],
        validators=[Optional()])
    mipyme_size = SelectField('Tamaño MIPYME',
        choices=[('', 'No aplica'),
                 ('micro', 'Micro (1-10 trabajadores)'),
                 ('pequena', 'Pequeña (11-35)'),
                 ('mediana', 'Mediana (36-100)')],
        validators=[Optional()])
    legal_name = StringField('Denominación Legal', validators=[Optional(), Length(max=200)])
    tax_id = StringField('NIT/ID Fiscal', validators=[Optional(), Length(max=50)])
    mercantile_registration = StringField('Inscripción Mercantil', validators=[Optional(), Length(max=50)])
    description = TextAreaField('Descripción', validators=[Optional()])
    province = StringField('Provincia', validators=[DataRequired(), Length(max=100)])
    municipality = StringField('Municipio', validators=[DataRequired(), Length(max=100)])
    address = StringField('Dirección', validators=[Optional(), Length(max=255)])
    email = StringField('Email', validators=[Optional(), Length(max=120)])
    phone = StringField('Teléfono', validators=[Optional(), Length(max=20)])
    employee_count = IntegerField('Número de Trabajadores', default=0)
    submit = SubmitField('Guardar')

class PartnerForm(FlaskForm):
    name = StringField('Nombre', validators=[DataRequired(), Length(max=200)])
    ci = StringField('CI', validators=[Optional(), Length(max=20)])
    phone = StringField('Teléfono', validators=[Optional(), Length(max=20)])
    email = StringField('Email', validators=[Optional(), Length(max=120)])
    partner_type = SelectField('Tipo',
        choices=[('empleado', 'Empleado'),
                 ('socio', 'Socio'),
                 ('externo', 'Externo')],
        validators=[DataRequired()])
    position = StringField('Cargo', validators=[Optional(), Length(max=100)])
    submit = SubmitField('Guardar')

class ActivityForm(FlaskForm):
    code = StringField('Código CACEI', validators=[Optional(), Length(max=20)])
    name = StringField('Nombre de la Actividad', validators=[DataRequired(), Length(max=500)])
    category = StringField('Categoría', validators=[Optional(), Length(max=100)])
    is_main = SelectField('¿Es principal?', choices=[('no', 'No'), ('si', 'Sí')])
    submit = SubmitField('Guardar')

# === RUTAS ===

@business_bp.route('/')
@business_bp.route('/dashboard')
@login_required
def dashboard():
    businesses = Business.query.filter_by(owner_id=current_user.id).all()
    return render_template('business/dashboard.html', businesses=businesses)

@business_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_business():
    form = BusinessForm()
    if form.validate_on_submit():
        business = Business(
            owner_id=current_user.id,
            name=form.name.data,
            business_type=form.business_type.data,
            legal_form=form.legal_form.data if form.business_type.data == 'mipyme' else None,
            mipyme_size=form.mipyme_size.data if form.business_type.data == 'mipyme' else None,
            legal_name=form.legal_name.data,
            tax_id=form.tax_id.data,
            mercantile_registration=form.mercantile_registration.data,
            description=form.description.data,
            province=form.province.data,
            municipality=form.municipality.data,
            address=form.address.data,
            email=form.email.data,
            phone=form.phone.data,
            employee_count=form.employee_count.data or 0
        )
        db.session.add(business)
        db.session.commit()
        flash('Negocio creado exitosamente!', 'success')
        return redirect(url_for('business.dashboard'))
    
    return render_template('business/form.html', form=form, title='Nuevo Negocio')

@business_bp.route('/<int:business_id>')
@login_required
def view_business(business_id):
    business = Business.query.get_or_404(business_id)
    if business.owner_id != current_user.id and not current_user.is_admin():
        flash('No tienes permiso para ver este negocio.', 'danger')
        return redirect(url_for('business.dashboard'))
    return render_template('business/view.html', business=business)

@business_bp.route('/<int:business_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_business(business_id):
    business = Business.query.get_or_404(business_id)
    if business.owner_id != current_user.id and not current_user.is_admin():
        flash('No tienes permiso para editar este negocio.', 'danger')
        return redirect(url_for('business.dashboard'))
    
    form = BusinessForm(obj=business)
    if form.validate_on_submit():
        form.populate_obj(business)
        db.session.commit()
        flash('Negocio actualizado.', 'success')
        return redirect(url_for('business.view_business', business_id=business.id))
    
    return render_template('business/form.html', form=form, title='Editar Negocio')

@business_bp.route('/<int:business_id>/partners', methods=['GET', 'POST'])
@login_required
def partners(business_id):
    business = Business.query.get_or_404(business_id)
    if business.owner_id != current_user.id and not current_user.is_admin():
        flash('No tienes permiso.', 'danger')
        return redirect(url_for('business.dashboard'))
    
    form = PartnerForm()
    if form.validate_on_submit():
        partner = BusinessPartner(
            business_id=business.id,
            name=form.name.data,
            ci=form.ci.data,
            phone=form.phone.data,
            email=form.email.data,
            partner_type=form.partner_type.data,
            position=form.position.data
        )
        db.session.add(partner)
        db.session.commit()
        flash('Socio agregado.', 'success')
        return redirect(url_for('business.partners', business_id=business.id))
    
    partners = BusinessPartner.query.filter_by(business_id=business.id, is_active=True).all()
    return render_template('business/partners.html', business=business, partners=partners, form=form)

@business_bp.route('/<int:business_id>/activities', methods=['GET', 'POST'])
@login_required
def activities(business_id):
    business = Business.query.get_or_404(business_id)
    if business.owner_id != current_user.id and not current_user.is_admin():
        flash('No tienes permiso.', 'danger')
        return redirect(url_for('business.dashboard'))
    
    form = ActivityForm()
    if form.validate_on_submit():
        activity = BusinessActivity(
            business_id=business.id,
            code=form.code.data,
            name=form.name.data,
            category=form.category.data,
            is_main=(form.is_main.data == 'si')
        )
        db.session.add(activity)
        db.session.commit()
        flash('Actividad agregada.', 'success')
        return redirect(url_for('business.activities', business_id=business.id))
    
    activities = BusinessActivity.query.filter_by(business_id=business.id, is_active=True).all()
    return render_template('business/activities.html', business=business, activities=activities, form=form)

@business_bp.route('/<int:business_id>/delete')
@login_required
def delete_business(business_id):
    business = Business.query.get_or_404(business_id)
    if business.owner_id != current_user.id and not current_user.is_admin():
        flash('No tienes permiso.', 'danger')
        return redirect(url_for('business.dashboard'))
    
    db.session.delete(business)
    db.session.commit()
    flash('Negocio eliminado.', 'info')
    return redirect(url_for('business.dashboard'))
