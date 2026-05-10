"""Project models for PRINCE2 PM System"""
from datetime import datetime
from backend.app import db

class Project(db.Model):
    """Project model"""
    __tablename__ = 'projects'
    
    id = db.Column(db.Integer, primary_key=True)
    project_name = db.Column(db.String(255), unique=True, nullable=False)
    description = db.Column(db.Text)
    start_date = db.Column(db.Date, nullable=False)
    planned_end_date = db.Column(db.Date, nullable=False)
    actual_end_date = db.Column(db.Date)
    status = db.Column(db.String(50), default='Planning')
    budget_allocated = db.Column(db.Numeric(12, 2), nullable=False)
    budget_spent = db.Column(db.Numeric(12, 2), default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    stages = db.relationship('ProjectStage', backref='project', lazy=True, cascade='all, delete-orphan')
    boq_items = db.relationship('BOQ', backref='project', lazy=True, cascade='all, delete-orphan')
    budget_tracking = db.relationship('BudgetTracking', backref='project', lazy=True, cascade='all, delete-orphan')
    material_orders = db.relationship('MaterialOrder', backref='project', lazy=True, cascade='all, delete-orphan')
    meetings = db.relationship('Meeting', backref='project', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_name': self.project_name,
            'description': self.description,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'planned_end_date': self.planned_end_date.isoformat() if self.planned_end_date else None,
            'actual_end_date': self.actual_end_date.isoformat() if self.actual_end_date else None,
            'status': self.status,
            'budget_allocated': float(self.budget_allocated),
            'budget_spent': float(self.budget_spent),
            'budget_remaining': float(self.budget_allocated - self.budget_spent)
        }

class ProjectStage(db.Model):
    """Project stage/phase model"""
    __tablename__ = 'project_stages'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    stage_name = db.Column(db.String(255), nullable=False)
    stage_number = db.Column(db.Integer, nullable=False)
    planned_start = db.Column(db.Date, nullable=False)
    planned_end = db.Column(db.Date, nullable=False)
    actual_start = db.Column(db.Date)
    actual_end = db.Column(db.Date)
    status = db.Column(db.String(50), default='Not Started')
    progress_percentage = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'stage_name': self.stage_name,
            'stage_number': self.stage_number,
            'planned_start': self.planned_start.isoformat() if self.planned_start else None,
            'planned_end': self.planned_end.isoformat() if self.planned_end else None,
            'actual_start': self.actual_start.isoformat() if self.actual_start else None,
            'actual_end': self.actual_end.isoformat() if self.actual_end else None,
            'status': self.status,
            'progress_percentage': self.progress_percentage
        }
