"""Main Flask application for PRINCE2 PM System"""
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from flask import render_template
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'sqlite:///prince2_pm.db'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')

# Initialize extensions
db = SQLAlchemy(app)
jwt = JWTManager(app)

# Register blueprints
from backend.routes import projects_bp, boq_bp, budget_bp, meetings_bp, whatsapp_bp

app.register_blueprint(projects_bp.bp)
app.register_blueprint(boq_bp.bp)
app.register_blueprint(budget_bp.bp)
app.register_blueprint(meetings_bp.bp)
app.register_blueprint(whatsapp_bp.bp)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return {
        'status': 'healthy',
        'version': '1.0.0'
    }, 200

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
