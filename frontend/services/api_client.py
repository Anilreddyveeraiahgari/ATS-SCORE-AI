
import asyncio
import json
from io import BytesIO
from types import SimpleNamespace

import requests
import streamlit as st

from fastapi import HTTPException, UploadFile
from fastapi.security import HTTPAuthorizationCredentials


@st.cache_resource
def _load_models():
    import spacy
    from sentence_transformers import SentenceTransformer

    nlp = spacy.load("en_core_web_sm")

    embedder = SentenceTransformer(
        "all-MiniLM-L6-v2",
        device="cpu",
    )

    return nlp, embedder


def _get_request():
    nlp, embedder = _load_models()

    return SimpleNamespace(
        app=SimpleNamespace(
            state=SimpleNamespace(
                nlp=nlp,
                embedder=embedder,
            )
        )
    )



def _get_user(access_token: str):
    if access_token == "native-google":
        from frontend.services.native_google import (
            get_native_google_user,
        )

        try:
            account = get_native_google_user()
        except Exception:
            raise HTTPException(
                status_code=401,
                detail="Google session is invalid. Sign in again.",
            ) from None

        if not account:
            raise HTTPException(
                status_code=401,
                detail="Google authentication required.",
            )

        return account["user_id"]

    from backend.api.auth import get_current_user

    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials=access_token,
    )

    return get_current_user(credentials)



def _execute(operation):
    try:
        return operation()

    except HTTPException as exc:
        response = requests.Response()
        response.status_code = exc.status_code
        response._content = json.dumps(
            {"detail": exc.detail}
        ).encode("utf-8")

        raise requests.HTTPError(
            str(exc.detail),
            response=response,
        ) from exc


def health_check():
    from backend.api.routes import health_check as backend_health

    return _execute(
        lambda: asyncio.run(
            backend_health(_get_request())
        )
    )


def analyze_resume(
    resume_file,
    access_token: str,
    job_description: str = "",
):
    from backend.api.routes import analyze_resume as backend_analyze

    async def run():
        user_id = _get_user(access_token)

        uploaded_file = UploadFile(
            file=BytesIO(resume_file.getvalue()),
            filename=resume_file.name,
        )

        try:
            result = await backend_analyze(
                request=_get_request(),
                resume=uploaded_file,
                job_description=job_description,
                user_id=user_id,
            )

            return result.model_dump(mode="json")

        finally:
            await uploaded_file.close()

    return _execute(lambda: asyncio.run(run()))


def get_history(access_token: str):
    from backend.api.routes import get_history as backend_history

    return _execute(
        lambda: asyncio.run(
            backend_history(
                user_id=_get_user(access_token)
            )
        )
    )


def delete_history_entry(
    analysis_id: str,
    access_token: str,
):
    from backend.api.routes import delete_history_entry as backend_delete

    return _execute(
        lambda: asyncio.run(
            backend_delete(
                analysis_id=analysis_id,
                user_id=_get_user(access_token),
            )
        )
    )


def generate_pdf(
    analysis_data: dict,
    access_token: str,
):
    from backend.api.routes import generate_pdf as backend_pdf
    from backend.models.schemas import AnalysisResponse

    response = _execute(
        lambda: asyncio.run(
            backend_pdf(
                data=AnalysisResponse.model_validate(analysis_data),
                user_id=_get_user(access_token),
            )
        )
    )

    return response.body


def get_history_pdf(
    analysis_id: str,
    access_token: str,
):
    from backend.api.routes import generate_history_pdf

    response = _execute(
        lambda: asyncio.run(
            generate_history_pdf(
                analysis_id=analysis_id,
                user_id=_get_user(access_token),
            )
        )
    )

    return response.body
