import os

from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

# Dummy Data for Speakers and Talks
# Speakers
speakers = {
    1: {"first_name": "Alice", "last_name": "Smith", "linkedin": "https://linkedin.com/in/alicesmith", "role": "Cloud Architect"},
    2: {"first_name": "Bob", "last_name": "Jones", "linkedin": "https://linkedin.com/in/bobjones", "role": "DevOps Engineer"},
    3: {"first_name": "Carol", "last_name": "Williams", "linkedin": "https://linkedin.com/in/carolwilliams", "role": "Data Scientist"},
    4: {"first_name": "Dave", "last_name": "Brown", "linkedin": "https://linkedin.com/in/davebrown", "role": "Security Specialist"},
    5: {"first_name": "Eve", "last_name": "Davis", "linkedin": "https://linkedin.com/in/evedavis", "role": "Product Manager"},
    6: {"first_name": "Frank", "last_name": "Miller", "linkedin": "https://linkedin.com/in/frankmiller", "role": "Frontend Developer"},
    7: {"first_name": "Grace", "last_name": "Wilson", "linkedin": "https://linkedin.com/in/gracewilson", "role": "Backend Developer"},
    8: {"first_name": "Hank", "last_name": "Moore", "linkedin": "https://linkedin.com/in/hankmoore", "role": "AI Researcher"},
}

# Talks
talks = [
    {
        "id": 1,
        "title": "Welcome & Keynote: The Future of Cloud",
        "description": "Kickoff the summit with a vision of what's next in cloud computing.",
        "category": "Keynote",
        "time": "09:00 - 10:00",
        "speakers": [1] 
    },
    {
        "id": 2,
        "title": "Scaling with Kubernetes",
        "description": "Deep dive into advanced Kubernetes patterns for massive scale.",
        "category": "Infrastructure",
        "time": "10:15 - 11:00",
        "speakers": [2]
    },
    {
        "id": 3,
        "title": "Data Lakes vs. Data Warehouses",
        "description": "Understanding the best storage solution for your big data needs.",
        "category": "Data",
        "time": "11:15 - 12:00",
        "speakers": [3]
    },
    {
        "id": 4,
        "title": "Securing Your Cloud Environment",
        "description": "Best practices for IAM, network security, and compliance.",
        "category": "Security",
        "time": "12:15 - 13:00",
        "speakers": [4]
    },
    {
        "id": "LUNCH",
        "title": "Lunch Break",
        "description": "Networking lunch provided.",
        "category": "Break",
        "time": "13:00 - 14:00",
        "speakers": []
    },
    {
        "id": 5,
        "title": "Building Serverless Applications",
        "description": "Leveraging Cloud Functions and Cloud Run for rapid development.",
        "category": "App Dev",
        "time": "14:00 - 14:45",
        "speakers": [6, 7]
    },
    {
        "id": 6,
        "title": "AI on Google Cloud",
        "description": "Introduction to Vertex AI and generative models.",
        "category": "AI/ML",
        "time": "15:00 - 15:45",
        "speakers": [8]
    },
    {
        "id": 7,
        "title": "Cloud FinOps",
        "description": "Managing and optimizing your cloud spend effectively.",
        "category": "Management",
        "time": "16:00 - 16:45",
        "speakers": [5]
    },
     {
        "id": 8,
        "title": "Closing Remarks & Networking",
        "description": "Wrap up and community networking.",
        "category": "General",
        "time": "17:00 - 18:00",
        "speakers": [1]
    }
]

# Helper to enrich talks with speaker data
def get_enriched_talks():
    enriched_talks = []
    for talk in talks:
        talk_data = talk.copy()
        talk_speakers = []
        for speaker_id in talk.get("speakers", []):
            if speaker_id in speakers:
                talk_speakers.append(speakers[speaker_id])
        talk_data["speaker_details"] = talk_speakers
        enriched_talks.append(talk_data)
    return enriched_talks

@app.route('/')
def index():
    current_date = datetime.now().strftime("%B %d, %Y")
    data = get_enriched_talks()
    return render_template('index.html', talks=data, date=current_date)

@app.route('/api/talks')
def api_talks():
    return jsonify(get_enriched_talks())

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "true").lower() == "true"
    app.run(debug=debug, port=port)
