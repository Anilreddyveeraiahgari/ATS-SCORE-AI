
import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

st.set_page_config(
    page_title="ATS Resume Scorer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.services import supabase_client
from frontend.services.native_google import get_native_google_user


# Initialize session state
for key, default in {
    "access_token": None,
    "refresh_token": None,
    "user_id": None,
    "user_email": None,
    "current_view": "landing",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


def set_account(result):
    if st.session_state.get("user_id") != result["user_id"]:
        st.session_state.pop("scorer_analysis", None)
        st.session_state.pop("scorer_pdf_bytes", None)

    st.session_state["access_token"] = result["access_token"]
    st.session_state["refresh_token"] = result.get("refresh_token")
    st.session_state["user_id"] = result["user_id"]
    st.session_state["user_email"] = result["email"]


# Native Google authentication
google_error = None

if st.user.is_logged_in:
    try:
        account = get_native_google_user()

        set_account({
            "access_token": "native-google",
            "user_id": account["user_id"],
            "email": account["email"],
        })

    except Exception as exc:
        print(
            "Missing attribute:",
            getattr(exc, "name", "Unknown"),
            flush=True,
        )

        print(
            "Google account linking error:",
            type(exc).__name__,
            "Error code:",
            getattr(exc, "code", "Unknown"),
            flush=True,
        )

        st.session_state["access_token"] = None
        st.session_state["user_id"] = None
        st.session_state["user_email"] = None
        st.session_state.pop("scorer_analysis", None)
        st.session_state.pop("scorer_pdf_bytes", None)

        google_error = (
            "Google account could not be securely linked. "
            "Sign out and try again."
        )

elif st.session_state.get("access_token") == "native-google":
    st.session_state.clear()
    st.rerun()


# Load CSS
css_path = Path(__file__).parent / "assets" / "styles.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


# Sidebar navigation
with st.sidebar:
    st.markdown("## Navigation")

    pages = {
        "🏠 Home": "landing",
        "🎯 ATS Scorer": "scorer",
        "📊 History": "history",
        "📚 Resources": "resources",
    }

    for label, page in pages.items():
        if st.button(label, use_container_width=True):
            st.session_state["current_view"] = page
            st.rerun()

    st.divider()
    st.markdown("### 👤 Account")

    if google_error:
        st.error(google_error)

        if st.button("Sign out of Google"):
            st.session_state.clear()
            st.logout()

    elif st.session_state.get("access_token"):
        st.success(
            f"Signed in as {st.session_state['user_email']}"
        )

        if st.button("Sign out", use_container_width=True):
            native_login = st.user.is_logged_in

            if not native_login:
                supabase_client.sign_out()

            st.session_state.clear()

            if native_login:
                st.logout()
            else:
                st.rerun()

    else:
        if st.button(
            "Continue with Google",
            use_container_width=True,
            type="primary",
        ):
            st.login()

        st.divider()

        tab_in, tab_up = st.tabs(["Sign in", "Sign up"])

        with tab_in:
            with st.form("signin_form"):
                email = st.text_input("Email")
                password = st.text_input(
                    "Password",
                    type="password",
                )
                submitted = st.form_submit_button("Sign in")

            if submitted:
                result = supabase_client.sign_in_with_password(
                    email,
                    password,
                )

                if "error" in result:
                    st.error(result["error"])
                else:
                    set_account(result)
                    st.rerun()

        with tab_up:
            with st.form("signup_form"):
                email_up = st.text_input("Email")
                password_up = st.text_input(
                    "Password",
                    type="password",
                )
                submitted_up = st.form_submit_button(
                    "Create account"
                )

            if submitted_up:
                result = supabase_client.sign_up_with_password(
                    email_up,
                    password_up,
                )

                if "error" in result:
                    st.error(result["error"])

                elif result.get("pending_confirmation"):
                    st.info(
                        "Check your email to confirm your account."
                    )

                else:
                    set_account(result)
                    st.rerun()


# Page rendering
current_view = st.session_state.get("current_view", "landing")

if current_view == "landing":
    from frontend.views import landing

    landing.render()

elif current_view == "scorer":
    from frontend.views import scorer

    scorer.render()

elif current_view == "history":
    from frontend.views import history

    history.render()

elif current_view == "resources":
    from frontend.views import resources

    resources.render()
