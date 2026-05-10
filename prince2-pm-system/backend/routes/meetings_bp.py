"""Meetings and transcription blueprint"""
from flask import Blueprint, request, jsonify
from backend.app import db
from backend.models.meeting import Meeting, AIRecommendation
from backend.models.project import Project
from datetime import datetime
import os

bp = Blueprint('meetings', __name__, url_prefix='/api/meetings')

@bp.route('/project/<int:project_id>', methods=['GET'])
def get_meetings(project_id):
    """Get meetings for project"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    meetings = Meeting.query.filter_by(project_id=project_id).all()
    return jsonify([m.to_dict() for m in meetings]), 200

@bp.route('/project/<int:project_id>', methods=['POST'])
def create_meeting(project_id):
    """Create meeting record"""
    project = Project.query.get(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    data = request.get_json()
    try:
        meeting = Meeting(
            project_id=project_id,
            meeting_title=data.get('meeting_title'),
            meeting_date=datetime.fromisoformat(data.get('meeting_date')).date(),
            meeting_time=datetime.fromisoformat(data.get('meeting_time')).time() if data.get('meeting_time') else None,
            duration_minutes=data.get('duration_minutes'),
            attendees=data.get('attendees')
        )
        
        db.session.add(meeting)
        db.session.commit()
        return jsonify(meeting.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@bp.route('/<int:meeting_id>/transcribe', methods=['POST'])
def upload_transcription(meeting_id):
    """Upload transcription and generate notes"""
    meeting = Meeting.query.get(meeting_id)
    if not meeting:
        return jsonify({'error': 'Meeting not found'}), 404
    
    data = request.get_json()
    try:
        meeting.transcription = data.get('transcription')
        meeting.meeting_notes = data.get('meeting_notes')
        meeting.action_items = data.get('action_items')
        
        db.session.commit()
        return jsonify(meeting.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
