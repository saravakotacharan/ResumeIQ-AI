
"""
ResumeIQ - Semantic AI Embedding Engine
=======================================

Purpose:
    Compares resume content with job requirements using
    Sentence Transformers and Cosine Similarity.

Original AI model:
    all-MiniLM-L6-v2

Scoring method:
    Cosine Similarity converted into a percentage.

Features:
    1. Loads the Sentence Transformer model.
    2. Caches the model using Streamlit.
    3. Converts resume and job description into embeddings.
    4. Calculates cosine similarity.
    5. Returns a similarity score between the two texts.

Important:
    This module preserves the original ResumeIQ AI model
    and its similarity calculation approach.
"""

import streamlit as st

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# MODEL CONFIGURATION
# ============================================================

MODEL_NAME = "all-MiniLM-L6-v2"


# ============================================================
# LOAD AND CACHE THE AI MODEL
# ============================================================

@st.cache_resource
def get_model():
    """
    Loads the Sentence Transformer model.

    Streamlit caches the loaded model so that it does not
    need to reload every time the application reruns.

    Returns:
        SentenceTransformer: Loaded semantic embedding model.
    """

    model = SentenceTransformer(MODEL_NAME)

    return model


# ============================================================
# CALCULATE SEMANTIC SIMILARITY
# ============================================================

def calculate_similarity(resume_text, job_description):
    """
    Calculates semantic similarity between a resume and
    a job description.

    Process:
        1. Validate the input texts.
        2. Load the cached AI model.
        3. Generate embeddings for both texts.
        4. Calculate cosine similarity.
        5. Convert similarity into a percentage.

    Args:
        resume_text (str):
            Extracted text from the candidate's resume.

        job_description (str):
            Target job description or role requirements.

    Returns:
        float:
            Semantic similarity percentage.

    Raises:
        ValueError:
            If either input is empty or invalid.
    """

    # --------------------------------------------------------
    # STEP 1: VALIDATE INPUT
    # --------------------------------------------------------

    if not isinstance(resume_text, str):
        raise ValueError("Resume text must be a string.")

    if not isinstance(job_description, str):
        raise ValueError("Job description must be a string.")

    resume_text = resume_text.strip()
    job_description = job_description.strip()

    if not resume_text:
        raise ValueError("Resume text cannot be empty.")

    if not job_description:
        raise ValueError("Job description cannot be empty.")

    # --------------------------------------------------------
    # STEP 2: LOAD THE CACHED MODEL
    # --------------------------------------------------------

    model = get_model()

    # --------------------------------------------------------
    # STEP 3: GENERATE TEXT EMBEDDINGS
    # --------------------------------------------------------

    texts = [
        resume_text,
        job_description
    ]

    embeddings = model.encode(texts)

    # --------------------------------------------------------
    # STEP 4: CALCULATE COSINE SIMILARITY
    # --------------------------------------------------------

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )

    # --------------------------------------------------------
    # STEP 5: CONVERT INTO PERCENTAGE
    # --------------------------------------------------------

    score = similarity[0][0] * 100

    return round(float(score), 2)


# ============================================================
# MODEL INFORMATION
# ============================================================

def get_embedding_configuration():
    """
    Returns information about the embedding configuration.

    Returns:
        dict: Model and similarity configuration.
    """

    return {
        "model_name": MODEL_NAME,
        "embedding_library": "Sentence Transformers",
        "similarity_method": "Cosine Similarity",
        "output_format": "Percentage",
        "model_caching": "Streamlit cache_resource"
    }
