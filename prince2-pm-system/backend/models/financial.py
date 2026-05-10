"""Financial models for PRINCE2 PM System"""
from datetime import datetime
from backend.app import db

class BOQ(db.Model):
    """Bill of Quantities model"""
    __tablename__ = 'boq'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    item_description = db.Column(db.String(255), nullable=False)
    unit = db.Column(db.String(50))
    quantity = db.Column(db.Numeric(10, 2))
    unit_price = db.Column(db.Numeric(12, 2))
    total_price = db.Column(db.Numeric(12, 2))
    category = db.Column(db.String(100))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'item_description': self.item_description,
            'unit': self.unit,
            'quantity': float(self.quantity) if self.quantity else 0,
            'unit_price': float(self.unit_price) if self.unit_price else 0,
            'total_price': float(self.total_price) if self.total_price else 0,
            'category': self.category,
            'notes': self.notes
        }

class BudgetTracking(db.Model):
    """Budget tracking model for Estimated vs Actual"""
    __tablename__ = 'budget_tracking'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    stage_id = db.Column(db.Integer, db.ForeignKey('project_stages.id'))
    estimated_cost = db.Column(db.Numeric(12, 2), nullable=False)
    actual_cost = db.Column(db.Numeric(12, 2), default=0)
    variance = db.Column(db.Numeric(12, 2))
    variance_reason = db.Column(db.Text)
    tracking_date = db.Column(db.Date, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        est = float(self.estimated_cost) if self.estimated_cost else 0
        act = float(self.actual_cost) if self.actual_cost else 0
        return {
            'id': self.id,
            'project_id': self.project_id,
            'stage_id': self.stage_id,
            'estimated_cost': est,
            'actual_cost': act,
            'variance': act - est,
            'variance_percentage': ((act - est) / est * 100) if est > 0 else 0,
            'variance_reason': self.variance_reason,
            'tracking_date': self.tracking_date.isoformat() if self.tracking_date else None
        }

class MaterialOrder(db.Model):
    """Material order and procurement tracking"""
    __tablename__ = 'material_orders'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    material_description = db.Column(db.String(255), nullable=False)
    quantity = db.Column(db.Numeric(10, 2))
    unit_price = db.Column(db.Numeric(12, 2))
    total_cost = db.Column(db.Numeric(12, 2))
    order_date = db.Column(db.Date, nullable=False)
    expected_delivery = db.Column(db.Date)
    actual_delivery = db.Column(db.Date)
    supplier_name = db.Column(db.String(255))
    status = db.Column(db.String(50), default='Ordered')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'material_description': self.material_description,
            'quantity': float(self.quantity) if self.quantity else 0,
            'unit_price': float(self.unit_price) if self.unit_price else 0,
            'total_cost': float(self.total_cost) if self.total_cost else 0,
            'order_date': self.order_date.isoformat() if self.order_date else None,
            'expected_delivery': self.expected_delivery.isoformat() if self.expected_delivery else None,
            'actual_delivery': self.actual_delivery.isoformat() if self.actual_delivery else None,
            'supplier_name': self.supplier_name,
            'status': self.status
        }
