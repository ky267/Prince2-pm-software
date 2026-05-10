# PRINCE2 Project Management System

A comprehensive project management tool built on PRINCE2 principles with AI-powered virtual assistant integration.

## Features

### Core Project Management
- **Bill of Quantities (BOQ)** with pricing breakdown
- **Budget Tracking**: Estimated vs Actual comparison
- **Project Stages**: Define and track project phases
- **Timeline Management**: Start dates, estimated end dates, actual dates
- **Variance Analysis**: Track reasons for runover/delays
- **Material Orders**: Track order dates and procurement

### AI Integration
- **WhatsApp Virtual Assistant**: Connected to your phone
- **Meeting Recording**: Automatic audio capture and transcription
- **Meeting Minutes**: Auto-generated bullet points and summaries
- **PowerPoint Integration**: Direct export of meeting notes to presentations
- **Project Analytics**: AI-driven insights and recommendations

## Tech Stack

- **Backend**: Python (Flask/FastAPI)
- **Database**: SQLite (local) / PostgreSQL (production)
- **Frontend**: React/Vue.js
- **AI/ML**: OpenAI API, Twilio WhatsApp, Azure Speech Services
- **Desktop**: Electron/PyQt for Windows

## Installation

```bash
git clone https://github.com/ky267/prince2-pm-system.git
cd prince2-pm-system
pip install -r requirements.txt
python run.py
```

## Project Structure

```
prince2-pm-system/
├── backend/
│   ├── app.py
│   ├── models/
│   ├── routes/
│   └── utils/
├── frontend/
│   ├── src/
│   └── package.json
├── ai_assistant/
│   ├── whatsapp_integration.py
│   ├── meeting_recorder.py
│   ├── transcription.py
│   └── ppt_generator.py
├── database/
│   └── schema.sql
└── requirements.txt
```

## Configuration

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_key_here
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
WHATSAPP_PHONE_NUMBER=your_whatsapp_number
AZURE_SPEECH_KEY=your_key
AZURE_SPEECH_REGION=your_region
DATABASE_URL=sqlite:///prince2_pm.db
```

## Quick Start

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Configure `.env` with your API keys
4. Run the application: `python run.py`
5. Access the web interface at `http://localhost:5000`

## License

MIT License
