"""PowerPoint generator for meeting notes"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from datetime import datetime
import os

class PowerPointGenerator:
    """Generate PowerPoint presentations from meeting notes"""
    
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(10)
        self.prs.slide_height = Inches(7.5)
    
    def create_title_slide(self, title, subtitle):
        """Create title slide"""
        slide_layout = self.prs.slide_layouts[6]  # Blank layout
        slide = self.prs.slides.add_slide(slide_layout)
        
        # Add background color
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = (0, 51, 102)  # Dark blue
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(54)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.color.rgb = (255, 255, 255)
        
        # Add subtitle
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.text = subtitle
        subtitle_frame.paragraphs[0].font.size = Pt(28)
        subtitle_frame.paragraphs[0].font.color.rgb = (200, 200, 200)
    
    def add_content_slide(self, title, content):
        """Add content slide with bullet points"""
        slide_layout = self.prs.slide_layouts[6]  # Blank layout
        slide = self.prs.slides.add_slide(slide_layout)
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(40)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.color.rgb = (0, 51, 102)
        
        # Add content
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.7))
        text_frame = content_box.text_frame
        text_frame.word_wrap = True
        
        if isinstance(content, list):
            for i, item in enumerate(content):
                if i > 0:
                    text_frame.add_paragraph()
                p = text_frame.paragraphs[i]
                p.text = item
                p.font.size = Pt(18)
                p.level = 0
        else:
            text_frame.text = content
    
    def generate_from_meeting(self, meeting_data):
        """Generate presentation from meeting data"""
        try:
            # Title slide
            self.create_title_slide(
                meeting_data['meeting_title'],
                f"Date: {meeting_data['meeting_date']} | Duration: {meeting_data.get('duration_minutes', 'N/A')} min"
            )
            
            # Meeting notes slide
            if meeting_data.get('meeting_notes'):
                notes = meeting_data['meeting_notes'].split('\n')
                self.add_content_slide('Meeting Notes', notes)
            
            # Action items slide
            if meeting_data.get('action_items'):
                items = meeting_data['action_items'].split('\n')
                self.add_content_slide('Action Items', items)
            
            # Save presentation
            output_dir = 'outputs/presentations'
            os.makedirs(output_dir, exist_ok=True)
            
            filename = f"{output_dir}/{meeting_data['meeting_title'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pptx"
            self.prs.save(filename)
            
            return filename
        except Exception as e:
            print(f"Error generating PowerPoint: {str(e)}")
            return None

def generate_meeting_presentation(meeting_data):
    """Convenience function to generate meeting presentation"""
    generator = PowerPointGenerator()
    return generator.generate_from_meeting(meeting_data)
