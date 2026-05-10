"""Bill of Quantities blueprint"""
from flask import Blueprint, request, jsonify
from backend.app import db
from backend.models.financial import BOQ
from backend.models.project import Project

bp = Blueprint('boq', __name__, url_prefix='/api/boq')

@bp.route('/project/<int:project_id>', methods=['GET'])
def get_project_boq(project_id):
    """Get BOQ for project"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    items = BOQ.query.filter_by(project_id=project_id).all()
    return jsonify([item.to_dict() for item in items]), 200

@bp.route('/project/<int:project_id>', methods=['POST'])
def add_boq_item(project_id):
    """Add BOQ item"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    data = request.get_json()
    try:
        # Calculate total price if not provided
        total_price = data.get('total_price')
        if not total_price and data.get('quantity') and data.get('unit_price'):
            total_price = float(data.get('quantity', 0)) * float(data.get('unit_price', 0))
        
        item = BOQ(
            project_id=project_id,
            item_description=data.get('item_description'),
            unit=data.get('unit'),
            quantity=float(data.get('quantity', 0)),
            unit_price=float(data.get('unit_price', 0)),
            total_price=total_price,
            category=data.get('category'),
            notes=data.get('notes')
        )
        
        db.session.add(item)
        db.session.commit()
        return jsonify(item.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@bp.route('/<int:item_id>', methods=['PUT'])
def update_boq_item(item_id):
    """Update BOQ item"""
    item = BOQ.query.get(item_id)
    if not item:
        return jsonify({'error': 'BOQ item not found'}), 404
    
    data = request.get_json()
    try:
        if 'quantity' in data:
            item.quantity = float(data['quantity'])
        if 'unit_price' in data:
            item.unit_price = float(data['unit_price'])
        if 'quantity' in data or 'unit_price' in data:
            item.total_price = float(item.quantity or 0) * float(item.unit_price or 0)
        if 'item_description' in data:
            item.item_description = data['item_description']
        
        db.session.commit()
        return jsonify(item.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
