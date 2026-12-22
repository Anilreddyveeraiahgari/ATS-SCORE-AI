
import time

import streamlit as st
from supabase import create_client
from supabase.lib.client_options import ClientOptions

from backend.core.config import SUPABASE_URL, SUPABASE_KEY


def get_native_google_user():
    if not st.user.is_logged_in:
        return None

    subject = getattr(st.user, "sub", "")
    email = getattr(st.user, "email", "")
    issuer = getattr(st.user, "iss", "")
    expires = getattr(st.user, "exp", 0)

    if (
        not subject
        or not email
        or issuer not in (
            "https://accounts.google.com",
            "accounts.google.com",
        )
        or getattr(st.user, "email_verified", False) is not True
        or float(expires) <= time.time()
    ):
        raise ValueError(
            "Google session is invalid or expired. Please sign in again."
        )

    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("Supabase backend is not configured.")

    cached = st.session_state.get("native_google_account")

    if cached and cached["subject"] == subject:
        return cached

    admin = create_client(
        SUPABASE_URL,
        SUPABASE_KEY,
        options=ClientOptions(
            auto_refresh_token=False,
            persist_session=False,
        ),
    )

    def resolve_user():
        return admin.rpc(
            "resolve_streamlit_google_user",
            {"p_google_sub": subject},
        ).execute().data

    user_id = resolve_user()

    if not user_id:
        try:
            response = admin.auth.admin.create_user(
                {
                    "email": email,
                    "email_confirm": True,
                    "app_metadata": {
                        "streamlit_google_sub": subject,
                    },
                }
            )

            user_id = response.user.id

        except Exception:
            user_id = resolve_user()

            if not user_id:
                raise ValueError(
                    "Unable to securely link this Google account."
                ) from None

    account = {
        "subject": subject,
        "user_id": str(user_id),
        "email": email,
    }

    st.session_state["native_google_account"] = account

    return account
