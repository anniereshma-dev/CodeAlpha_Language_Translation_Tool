"""
Language Translation Tool
CodeAlpha AI Internship - Task 1

Built with Streamlit and deep-translator (MyMemoryTranslator only).
No API key is required. An internet connection is required.
"""

import streamlit as st
from deep_translator import MyMemoryTranslator
from deep_translator.exceptions import (
    LanguageNotSupportedException,
    NotValidPayload,
    RequestError,
    TooManyRequests,
    TranslationNotFound,
)

# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

MAX_CHARS = 1000
MAX_BYTES = 500

LANGUAGES = {
    "English": ("🇬🇧", "english"),
    "Tamil": ("🇮🇳", "tamil india"),
    "Hindi": ("🇮🇳", "hindi"),
    "Malayalam": ("🇮🇳", "malayalam"),
    "Telugu": ("🇮🇳", "telugu"),
    "Kannada": ("🇮🇳", "kannada"),
    "French": ("🇫🇷", "french"),
    "German": ("🇩🇪", "german"),
    "Spanish": ("🇪🇸", "spanish"),
    "Japanese": ("🇯🇵", "japanese"),
    "Chinese": ("🇨🇳", "chinese simplified"),
}

LANGUAGE_NAMES = list(LANGUAGES.keys())

DEFAULT_SOURCE = "English"
DEFAULT_TARGET = "Tamil"


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered",
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>

    /* Background */

    .stApp {
        background: linear-gradient(
            160deg,
            #f4f8ff 0%,
            #ece9ff 50%,
            #e3f8fb 100%
        );
    }

    /* Main Header */

    .header-box {
        background: linear-gradient(
            135deg,
            #8fb8ff 0%,
            #b5a8f5 55%,
            #8fe0ea 100%
        );

        padding: 2rem 1.5rem;
        border-radius: 24px;
        text-align: center;
        margin-bottom: 1.5rem;

        box-shadow: 0 10px 28px
        rgba(143, 150, 235, 0.35);
    }

    .header-box h1 {
        color: white;
        font-size: 2.1rem;
        margin: 0;
        text-shadow: 0 2px 8px
        rgba(70, 70, 150, 0.25);
    }

    .header-box p {
        color: white;
        margin-top: 0.5rem;
        font-size: 1.05rem;
    }

    /* Cards */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: white;
        border-radius: 20px;
        border: 1px solid #e1defa;

        box-shadow: 0 6px 20px
        rgba(150, 150, 220, 0.18);
    }

    /* Labels */

    .stApp label p,
    .stApp h3 {
        color: #3b4a8a !important;
        font-weight: 600;
    }

    .stApp [data-testid="stCaptionContainer"] {
        color: #5f6b99 !important;
    }

    /* Buttons */

    div.stButton > button {
        border-radius: 14px;
        font-weight: 600;
        padding: 0.55rem 1rem;
        width: 100%;

        border: 1px solid #c9c3f5;
        background: white;
        color: #4a5aa8;

        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background: #f1eeff;
        border-color: #9d92ee;
        color: #3b4a8a;

        transform: translateY(-2px);

        box-shadow: 0 6px 14px
        rgba(150, 140, 230, 0.3);
    }

    div.stButton > button[kind="primary"],
    div.stButton > button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(
            135deg,
            #7ea8f8 0%,
            #a393f0 100%
        );

        color: white;
        border: none;
    }

    div.stButton > button[kind="primary"]:hover,
    div.stButton > button[data-testid="stBaseButton-primary"]:hover {
        background: linear-gradient(
            135deg,
            #6a96ee 0%,
            #917fe8 100%
        );

        color: white;
    }

    /* Result Heading */

    .result-label {
        color: #3b4a8a;
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 0.4rem;
    }

    </style>

    <div class="header-box">
        <h1>🌍 Language Translation Tool ✨</h1>
        <p>Translate text between 11 languages 💬</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

st.session_state.setdefault("source_lang", DEFAULT_SOURCE)
st.session_state.setdefault("target_lang", DEFAULT_TARGET)
st.session_state.setdefault("input_text", "")
st.session_state.setdefault("translated_text", "")
st.session_state.setdefault("result_language", "")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def language_label(name):
    """Return language name with its flag."""
    flag, _ = LANGUAGES[name]
    return f"{flag} {name}"


def swap_languages():
    """Swap source and target languages."""

    st.session_state.source_lang, st.session_state.target_lang = (
        st.session_state.target_lang,
        st.session_state.source_lang,
    )

    st.session_state.translated_text = ""
    st.session_state.result_language = ""


def clear_all():
    """Clear the application fields."""

    st.session_state.source_lang = DEFAULT_SOURCE
    st.session_state.target_lang = DEFAULT_TARGET
    st.session_state.input_text = ""
    st.session_state.translated_text = ""
    st.session_state.result_language = ""



def translate_text(text, source_name, target_name):
    """Translate text using MyMemoryTranslator."""

    source_language = LANGUAGES[source_name][1]
    target_language = LANGUAGES[target_name][1]

    if len(text) > 450:
        return "", "Text is too long. Please enter fewer than 450 characters."

    try:
        translator = MyMemoryTranslator(
            source=source_language,
            target=target_language
        )

        result = translator.translate(text)

        if not result or not result.strip():
            return "", "No translation received. Please try again."

        warning_messages = [
            "MYMEMORY WARNING",
            "QUERY LENGTH LIMIT EXCEEDED"
        ]

        if any(warning in result.upper() for warning in warning_messages):
            return "", "Translation service limit reached. Please try again later."

        return result, None

    except TooManyRequests:
        return "", "Too many requests. Please wait and try again."

    except LanguageNotSupportedException:
        return "", "This language pair is not supported."

    except NotValidPayload:
        return "", "Invalid text. Please try again."

    except TranslationNotFound:
        return "", "No translation found."

    except RequestError:
        return "", "Network error. Check your internet connection."

    except ConnectionError:
        return "", "Connection failed. Check your internet connection."

    except Exception:
        return "", "Something went wrong. Please try again."



# --------------------------------------------------
# MAIN USER INTERFACE
# --------------------------------------------------

with st.container(border=True):

    col_from, col_swap, col_to = st.columns([5, 2, 5])

    with col_from:

        st.selectbox(
            "🌍 From",
            LANGUAGE_NAMES,
            key="source_lang",
            format_func=language_label,
        )

    with col_swap:

        st.markdown("&nbsp;")

        st.button(
            "🔄 Swap",
            on_click=swap_languages,
        )

    with col_to:

        st.selectbox(
            "🎯 To",
            LANGUAGE_NAMES,
            key="target_lang",
            format_func=language_label,
        )

    # Input Area

    st.text_area(
        "✏️ Enter your text",
        key="input_text",
        height=170,
        max_chars=MAX_CHARS,
        placeholder="Type or paste the text you want to translate...",
    )

    st.caption(
        f"Maximum {MAX_CHARS} characters. "
        "The free translation service also has a request-size limit."
    )

    st.caption(
        "💡 Tip: Enter complete sentences for better translation accuracy.")
    col_translate, col_clear = st.columns([3, 1]
    )

    with col_translate:

        translate_clicked = st.button(
            "✨ Translate",
            type="primary",
        )

    with col_clear:

        st.button(
            "🧹 Clear",
            on_click=clear_all,
        )


# --------------------------------------------------
# TRANSLATION PROCESS
# --------------------------------------------------

if translate_clicked:

    user_text = st.session_state.input_text.strip()

    st.session_state.translated_text = ""
    st.session_state.result_language = ""

    if not user_text:

        st.warning("⚠️ Please enter some text to translate.")

    elif st.session_state.source_lang == st.session_state.target_lang:

        st.warning(
            "⚠️ Source and target languages are the same. "
            "Please choose different languages."
        )

    elif len(user_text.encode("utf-8")) > MAX_BYTES:

        st.warning(
            "⚠️ Your text exceeds the free service's "
            "single-request size limit. Please shorten it."
        )

    else:

        with st.spinner("✨ Translating your text..."):

            translated, error = translate_text(
                user_text,
                st.session_state.source_lang,
                st.session_state.target_lang,
            )

        if error:

            st.error(f"❌ {error}")

        else:

            st.session_state.translated_text = translated
            st.session_state.result_language = (
                st.session_state.target_lang
            )


# --------------------------------------------------
# TRANSLATION RESULT
# --------------------------------------------------

if st.session_state.translated_text:

    with st.container(border=True):

        st.markdown(
            f'<div class="result-label">'
            f'💬 Translation in '
            f'{language_label(st.session_state.result_language)}'
            f'</div>',
            unsafe_allow_html=True,
        )

        # Streamlit provides a built-in copy button

        st.code(
            st.session_state.translated_text,
            language=None,
            wrap_lines=True,
        )

        st.caption(
            "📋 Click the copy icon at the top-right "
            "of the result box to copy your translation."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "🌐 An internet connection is required. "
    "Translation is powered by the free MyMemory service "
    "through deep-translator. Speed, availability and "
    "usage limits are controlled by the service."
)