# Import necessary Flask components
from flask import Flask, render_template

# Create the Flask application instance
app = Flask(__name__)

# --- Mock Data Section ---
# Updated with Julios's details
resume_data = {
    "name": "Julios Borge Campaner",
    "title": "Junior Stack Developer",
    "contact": {
        "email": "campanerjulios50@gmail.com",
        "phone": "09263471432",
        "linkedin": "linkedin.com/in/juliosGwapo",
        "github": "github.com/juls00100"
    },
    "summary": "A member of wakanda forever! Please choose me thank you.",
    "experience": [
        {
            "role": "Junior Web Developer",
            "company": "CCC Studio",
            "duration": "2022",
            "description": [
                "I know basic works and loads in studio",
                "I have a background here in editing, capturing, and documentation.",
                "Helped the owner to foster and grow his shop."
            ]
        },
        {
            "role": "Junior Programmer",
            "company": "Maldives Computer Inc.",
            "duration": "2021 - 2022",
            "description": [
                "Maintained and updated legacy Python scripts for data processing tasks.",
                "Assisted in frontend development using HTML, CSS, and basic JavaScript."
            ]
        }
    ],
    "education": [
        {
            "degree": "B.S. in Information Technology",
            "institution": "St. Cecelia's College INC",
            "duration": "2017 - 2021",
            "details": "Graduated with Summa Cum Laude."
        }
    ],
    "skills": {
        "Programming Languages": ["Python", "JavaScript", "SQL", "HTML5", "CSS3"],
        "Frameworks & Libraries": ["Flask", "React", "Tailwind CSS", "Bootstrap", "Jinja2"],
        "Tools & Platforms": ["Git", "Docker", "AWS", "VS Code", "PostgreSQL"]
    }
}


# Define the main route (the homepage)
@app.route('/')
def index():
    # Render the HTML template and pass the Python dictionary (resume_data) to it
    # The 'resume' variable will be accessible in index.html
    return render_template('index.html', resume=resume_data)

# Run the application if this script is executed directly
if __name__ == '__main__':
    # Set debug=True for automatic reloading during development
    app.run(debug=True)
