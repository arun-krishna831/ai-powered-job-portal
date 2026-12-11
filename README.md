# AI-Powered Job Portal

A job portal built using Django REST Framework that connects candidates and employers. It includes AI-powered resume analysis and semantic job matching to help candidates discover relevant job opportunities.

## Features

### Authentication and User Management
- Candidate and employer registration and login.
- Token-based authentication.
- Role-based permissions.

### Candidate Features
- Manage candidate profile.
- Upload PDF resumes.
- View available jobs.
- Apply for jobs.
- View their own applications.
- Analyze resumes using AI.
- Find relevant jobs using AI matching.

### Employer Features
- Create and manage companies.
- Post and manage job listings.
- View applications received for their jobs.
- Review applications and update application status.

### AI Features

**1. AI Resume Analyzer**
- Uses Groq API and an LLM to analyze PDF resumes.
- Extracts skills and experience summaries.
- Identifies strengths and areas for improvement.
- Suggests skills to learn.

**2. AI Job Matching**
- Uses Sentence Transformers and the `all-MiniLM-L6-v2` pretrained model.
- Converts resumes and job descriptions into embeddings.
- Uses cosine similarity to calculate semantic similarity.
- Ranks active jobs based on resume relevance.
- Automatically retrieves the candidate's latest uploaded application resume.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Groq API
- `openai/gpt-oss-20b`
- Sentence Transformers
- Scikit-learn
- PyMuPDF
- drf-spectacular (Swagger API documentation)

## Installation and Setup

1. Clone the repository.

2. Create and activate a virtual environment.

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

5. Run migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

## API Documentation

Swagger documentation is available at:

`http://127.0.0.1:8000/api/docs/`

## AI Job Matching

The job matching feature compares a candidate's uploaded resume with active job descriptions and ranks jobs according to cosine similarity scores.

**Note:** Similarity scores indicate semantic relevance, not the probability of getting a job.

## Security

- API keys are stored in environment variables.
- Authentication and role-based permissions protect API endpoints.
- Candidate resumes and local database files are excluded from Git.

## Project Status

Core job portal APIs and AI features are implemented.