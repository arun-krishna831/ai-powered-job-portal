from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from applications.models import Application

from jobs.models import Job


# Load the pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text):
    embedding = model.encode(text)
    return embedding


def calculate_similarity(resume_text, job_description):

    resume_embedding = generate_embedding(resume_text)

    job_embedding = generate_embedding(job_description)

    score = cosine_similarity(
        [resume_embedding],
        [job_embedding]
    )

    return float(score[0][0])


def match_jobs(resume_text):

    jobs = Job.objects.filter(is_active=True)

    results = []

    for job in jobs:

        job_text = f"""
        Job Title: {job.title}
        Description: {job.description}
        Requirements: {job.requirements}
        """

        score = calculate_similarity(resume_text, job_text)

        results.append({
            "job_id": job.id,
            "title": job.title,
            "company": job.company.name,
            "location": job.location,
            "job_type": job.job_type,
            "similarity_score": round(score, 4)
        })

    results.sort(
        key=lambda x: x["similarity_score"],
        reverse=True
    )

    return results

def get_candidate_resume(candidate):

    application = Application.objects.filter(
        candidate=candidate
    ).order_by('-applied_at').first()

    if not application:
        return None

    if not application.resume:
        return None

    from .services import extract_text_from_pdf

    with application.resume.open('rb') as resume_file:
        resume_text = extract_text_from_pdf(resume_file)

    return resume_text


def get_matching_jobs(candidate):

    resume_text = get_candidate_resume(candidate)

    if not resume_text:
        return None

    matching_jobs = match_jobs(resume_text)

    return matching_jobs