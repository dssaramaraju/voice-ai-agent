Voice AI Appointment Agent

A multilingual AI-powered healthcare appointment assistant that allows users to book, cancel, and reschedule doctor appointments using voice commands.

Built using:

FastAPI
Streamlit
Speech Recognition
Text-to-Speech
AI Intent Processing
JSON-based Appointment Storage

Features
🎤 Voice-based appointment booking
❌ Appointment cancellation
🔄 Appointment rescheduling
🌍 Multilingual support
English
Hindi
Tamil
🧠 AI intent recognition
📅 Appointment history tracking
🔊 Voice responses using Text-to-Speech
💾 Persistent appointment storage using JSON

Supported Doctors
Doctor	        Available Slots
Cardiologist	10:00 AM, 11:00 AM, 2:00 PM, 4:00 PM
Dermatologist	9:00 AM, 1:00 PM, 3:00 PM, 5:00 PM

Project Structure

VOICE-AI-AGENT/
│
├── agent/
│   ├── ai_agent.py
│   └── tool_executor.py
│
├── backend/
│   ├── ai_routes.py
│   └── main.py
│
├── database/
│   └── appointments.py
│
├── memory/
│   └── memory_manager.py
│
├── services/
│   └── language_detection.py
│
├── voice/
│   ├── speech_to_text.py
│   ├── text_to_speech.py
│   └── voice_input.py
│
├── appointments.json
├── app.py
├── requirements.txt
├── README.md
└── .env

Technologies Used
Technology	        Purpose
FastAPI	                Backend API
Streamlit	        Frontend UI
SpeechRecognition       Voice-to-text
gTTS	                Text-to-speech
Python	                Core programming
JSON	                Appointment database

1. Clone Repository
git clone <your-github-repository-link>
2. Open Project Folder
cd voice-ai-agent
3. Create Virtual Environment Windows
python -m venv venv
4. Activate Virtual Environment Windows
venv\Scripts\activate
5. Install Requirements
pip install -r requirements.txt

Running the Project
Step 1 — Start FastAPI Backend
uvicorn backend.main:app --reload

Backend runs on:
http://127.0.0.1:8000

Step 2 — Start Streamlit Frontend

Open another terminal and run:

streamlit run app.py

Frontend runs on:
http://localhost:8501

Sample Voice Commands
Booking
Book cardiologist appointment for Ramaraju at 2 PM
Cancellation
Cancel cardiologist appointment at 2 PM
Rescheduling
Reschedule cardiologist appointment from 2 PM to 11 AM

Multilingual Support
Hindi Example
मुझे 2:00pm कार्डियोलॉजिस्ट अप्वाइंटमेंट बुक करनी है
Tamil Example
2 மணிக்கு கார்டியாலஜிஸ்ட் appointment வேண்டும்

Appointment Storage

Appointments are stored in:
appointments.json

Example:

[
    {
        "patient_name": "Ramaraju",
        "doctor": "cardiologist",
        "time": "2:00 PM"
    }
]

AI Workflow
Voice Input
    ↓
Speech-to-Text
    ↓
Language Detection
    ↓
AI Intent Processing
    ↓
Tool Execution
    ↓
Appointment Storage
    ↓
Voice Response

Testing Instructions
Scenario	        Expected Result
Book appointment	Appointment confirmed
Cancel appointment	Appointment removed
Reschedule appointment	Appointment updated
Language switching	Correct language detected
Conflict booking	Slot already booked

Screenshots

[homepage](home.png)
![booking](booking.png)
![history](history.png)

Future Improvements
Database integration using MySQL
OpenAI LLM integration
Doctor authentication
User login system
Real-time scheduling
Calendar integration

Common Issues
Backend Not Running

Ensure FastAPI server is started:

uvicorn backend.main:app --reload
Streamlit Not Opening

Run:

streamlit run app.py
Voice Not Detecting Properly
Speak clearly
Use supported doctor names
Ensure microphone permissions are enabled

Author

Datla Satya Srinivasa Atchuta Ramaraju
