"""Meeting and AI models for PRINCE2 PM System"""
from datetime import datetime
from backend.app import db

class Meeting(db.Model):
    """Meeting recording and transcription model"""
    __tablename__ = 'meetings'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    meeting_title = db.Column(db.String(255), nullable=False)
    meeting_date = db.Column(db.Date, nullable=False)
    meeting_time = db.Column(db.Time)
    duration_minutes = db.Column(db.Integer)
    attendees = db.Column(db.Text)
    audio_file_path = db.Column(db.String(500))
    transcription = db.Column(db.Text)
    meeting_notes = db.Column(db.Text)
    action_items = db.Column(db.Text)
    ppt_generated = db.Column(db.Boolean, default=False)
    ppt_file_path = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'meeting_title': self.meeting_title,
            'meeting_date': self.meeting_date.isoformat() if self.meeting_date else None,
            'meeting_time': self.meeting_time.isoformat() if self.meeting_time else None,
            'duration_minutes': self.duration_minutes,
            'attendees': self.attendees,
            'audio_file_path': self.audio_file_path,
            'transcription': self.transcription,
            'meeting_notes': self.meeting_notes,
            'action_items': self.action_items,
            'ppt_generated': self.ppt_generated,
            'ppt_file_path': self.ppt_file_path
        }

class WhatsAppMessage(db.Model):
    """WhatsApp AI Assistant messages"""
    __tablename__ = 'whatsapp_messages'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'))
    sender_phone = db.Column(db.String(20), nullable=False)
    message_text = db.Column(db.Text, nullable=False)
    message_type = db.Column(db.String(50))
    ai_response = db.Column(db.Text)
    attachment_path = db.Column(db.String(500))
    processed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'sender_phone': self.sender_phone,
            'message_text': self.message_text,
            'message_type': self.message_type,
            'ai_response': self.ai_response,
            'processed': self.processed,
            'created_at': self.created_at.isoformat()
        }

class AIRecommendation(db.Model):
    """AI-generated recommendations"""
    __tablename__ = 'ai_recommendations'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    recommendation_type = db.Column(db.String(100))
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    priority = db.Column(db.String(20), default='Medium')
    status = db.Column(db.String(50), default='Open')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'recommendation_type': self.recommendation_type,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }
