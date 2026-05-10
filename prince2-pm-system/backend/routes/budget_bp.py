"""Budget tracking blueprint"""
from flask import Blueprint, request, jsonify
from backend.app import db
from backend.models.financial import BudgetTracking, MaterialOrder
from backend.models.project import Project
from datetime import datetime

bp = Blueprint('budget', __name__, url_prefix='/api/budget')

@bp.route('/project/<int:project_id>', methods=['GET'])
def get_budget_tracking(project_id):
    """Get budget tracking for project"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    tracking = BudgetTracking.query.filter_by(project_id=project_id).all()
    return jsonify([t.to_dict() for t in tracking]), 200

@bp.route('/project/<int:project_id>', methods=['POST'])
def add_budget_tracking(project_id):
    """Add budget tracking entry"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    data = request.get_json()
    try:
        tracking = BudgetTracking(
            project_id=project_id,
            stage_id=data.get('stage_id'),
            estimated_cost=float(data.get('estimated_cost', 0)),
            actual_cost=float(data.get('actual_cost', 0)),
            variance_reason=data.get('variance_reason')
        )
        
        db.session.add(tracking)
        db.session.commit()
        return jsonify(tracking.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@bp.route('/orders/project/<int:project_id>', methods=['GET'])
def get_material_orders(project_id):
    """Get material orders for project"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    orders = MaterialOrder.query.filter_by(project_id=project_id).all()
    return jsonify([o.to_dict() for o in orders]), 200

@bp.route('/orders/project/<int:project_id>', methods=['POST'])
def create_material_order(project_id):
    """Create material order"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    data = request.get_json()
    try:
        order = MaterialOrder(
            project_id=project_id,
            material_description=data.get('material_description'),
            quantity=float(data.get('quantity', 0)),
            unit_price=float(data.get('unit_price', 0)),
            total_cost=float(data.get('total_cost', 0)),
            order_date=datetime.fromisoformat(data.get('order_date')).date(),
            expected_delivery=datetime.fromisoformat(data.get('expected_delivery')).date() if data.get('expected_delivery') else None,
            supplier_name=data.get('supplier_name'),
            status=data.get('status', 'Ordered')
        )
        
        db.session.add(order)
        db.session.commit()
        return jsonify(order.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
