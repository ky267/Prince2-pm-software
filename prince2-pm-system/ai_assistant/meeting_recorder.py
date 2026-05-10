"""Meeting recording and transcription handler"""
import os
import speech_recognition as sr
from pydub import AudioSegment
from azure.cognitiveservices.speech import speechconfig, AudioConfig, SpeechRecognizer
from dotenv import load_dotenv

load_dotenv()

class MeetingRecorder:
    """Handle meeting recording and transcription"""
    
    def __init__(self):
        self.speech_config = speechconfig.SpeechConfig(
            subscription=os.getenv('AZURE_SPEECH_KEY'),
            region=os.getenv('AZURE_SPEECH_REGION')
        )
        self.speech_config.speech_recognition_language = "en-US"
    
    def transcribe_audio(self, audio_file_path):
        """Transcribe audio file to text"""
        try:
            audio_config = AudioConfig(filename=audio_file_path)
            recognizer = SpeechRecognizer(
                speech_config=self.speech_config,
                audio_config=audio_config
            )
            
            result = recognizer.recognize_once()
            
            if result:
                return result.text
            else:
                return "Unable to transcribe audio"
        except Exception as e:
            return f"Error transcribing: {str(e)}"
    
    def generate_meeting_notes(self, transcription):
        """Generate bullet-point meeting notes from transcription"""
        import openai
        openai.api_key = os.getenv('OPENAI_API_KEY')
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at creating concise, professional meeting notes in bullet-point format."
                    },
                    {
                        "role": "user",
                        "content": f"Create meeting notes in bullet-point format from this transcription:\n\n{transcription}"
                    }
                ],
                temperature=0.5,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating notes: {str(e)}"
    
    def extract_action_items(self, transcription):
        """Extract action items from meeting transcription"""
        import openai
        openai.api_key = os.getenv('OPENAI_API_KEY')
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": "Extract action items from the meeting transcription. Format as numbered list with owner and deadline if mentioned."
                    },
                    {
                        "role": "user",
                        "content": transcription
                    }
                ],
                temperature=0.5,
                max_tokens=300
            )
            
            return response.choices[0].message.content
        except Exception as e:
            return f"Error extracting action items: {str(e)}"

recorder = MeetingRecorder()
