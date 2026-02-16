# Mini Resume Management API

This project is a simple Resume Management REST API built using FastAPI.

It allows:
- Uploading candidate resumes (PDF/DOC/DOCX)
- Storing candidate details in memory
- Filtering candidates by skill, experience, and graduation year
- Fetching candidate by ID
- Deleting candidate

Python Version Used:
3.11

Installation Steps:

1. Clone the repository
2. Create virtual environment
   python -m venv venv

3. Activate environment
   Windows:
   venv\Scripts\activate

4. Install dependencies
   pip install -r requirements.txt

Running the Application:

uvicorn main:app --reload

API will run at:
http://127.0.0.1:8000

Health Check:
GET /health

Example: Create Candidate

POST /candidates

Form Data:
- full_name
- dob
- contact_number
- contact_address
- education_qualification
- graduation_year
- years_of_experience
- skill_set (comma separated)
- resume file

Example Response:

{
  "message": "Candidate created successfully",
  "candidate_id": "generated-uuid"
}
