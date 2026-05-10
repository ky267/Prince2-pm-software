"""Projects blueprint"""
from flask import Blueprint, request, jsonify
from backend.app import db
from backend.models.project import Project, ProjectStage
from datetime import datetime

bp = Blueprint('projects', __name__, url_prefix='/api/projects')

@bp.route('', methods=['GET'])
def get_projects():
    """Get all projects"""
    projects = Project.query.all()
    return jsonify([p.to_dict() for p in projects]), 200

@bp.route('/<int:project_id>', methods=['GET'])
def get_project(project_id):
    """Get specific project"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    return jsonify(project.to_dict()), 200

@bp.route('', methods=['POST'])
def create_project():
    """Create new project"""
    data = request.get_json()
    
    try:
        project = Project(
            project_name=data.get('project_name'),
            description=data.get('description'),
            start_date=datetime.fromisoformat(data.get('start_date')).date(),
            planned_end_date=datetime.fromisoformat(data.get('planned_end_date')).date(),
            budget_allocated=float(data.get('budget_allocated', 0))
        )
        
        db.session.add(project)
        db.session.commit()
        
        return jsonify(project.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@bp.route('/<int:project_id>', methods=['PUT'])
def update_project(project_id):
    """Update project"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    data = request.get_json()
    try:
        if 'project_name' in data:
            project.project_name = data['project_name']
        if 'description' in data:
            project.description = data['description']
        if 'status' in data:
            project.status = data['status']
        if 'budget_spent' in data:
            project.budget_spent = float(data['budget_spent'])
        if 'actual_end_date' in data:
            project.actual_end_date = datetime.fromisoformat(data['actual_end_date']).date()
        
        db.session.commit()
        return jsonify(project.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@bp.route('/<int:project_id>/stages', methods=['POST'])
def create_stage(project_id):
    """Create project stage"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    data = request.get_json()
    try:
        stage = ProjectStage(
            project_id=project_id,
            stage_name=data.get('stage_name'),
            stage_number=data.get('stage_number'),
            planned_start=datetime.fromisoformat(data.get('planned_start')).date(),
            planned_end=datetime.fromisoformat(data.get('planned_end')).date()
        )
        
        db.session.add(stage)
        db.session.commit()
        return jsonify(stage.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
