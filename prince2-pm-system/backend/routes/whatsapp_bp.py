"""WhatsApp integration blueprint"""
from flask import Blueprint, request, jsonify
from backend.app import db
from backend.models.meeting import WhatsAppMessage
from ai_assistant.whatsapp_handler import handle_whatsapp_message

bp = Blueprint('whatsapp', __name__, url_prefix='/api/whatsapp')

@bp.route('/webhook', methods=['POST'])
def whatsapp_webhook():
    """WhatsApp webhook endpoint"""
    data = request.get_json()
    
    try:
        # Store message
        message = WhatsAppMessage(
            sender_phone=data.get('sender_phone'),
            message_text=data.get('message_text'),
            message_type=data.get('message_type'),
            project_id=data.get('project_id')
        )
        
        db.session.add(message)
        db.session.commit()
        
        # Process with AI handler
        response = handle_whatsapp_message(data)
        message.ai_response = response['response']
        message.processed = True
        db.session.commit()
        
        return jsonify({'status': 'ok', 'response': response}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@bp.route('/messages/<int:project_id>', methods=['GET'])
def get_messages(project_id):
    """Get WhatsApp messages for project"""
    messages = WhatsAppMessage.query.filter_by(project_id=project_id).all()
    return jsonify([m.to_dict() for m in messages]), 200
