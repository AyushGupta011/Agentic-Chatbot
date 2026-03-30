import streamlit as st
import os
import sys
import base64
from string import Template
from pathlib import Path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from src.langgraph.ui.uiconfig import Config


class LoadUI:
    def __init__(self):
        self.config = Config()
        self.user_controls={}
        self.gojo_background_candidates = [
            Path("assets/satoru-background.webp"),
            Path("assets/gojo-background.jpg"),
            Path("assets/gojo-background.jpeg"),
            Path("assets/gojo-background.png"),
            Path("assets/gojo-background.webp"),
            Path("src/assets/satoru-background.webp"),
            Path("src/assets/gojo-background.jpg"),
            Path("src/assets/gojo-background.jpeg"),
            Path("src/assets/gojo-background.png"),
            Path("src/assets/gojo-background.webp"),
        ]
        self.theme_presets = {
            "Monochrome": {
                "bg1": "#050505",
                "bg2": "#101010",
                "bg3": "#1a1a1a",
                "accent": "#ffffff",
                "accent2": "#d9d9d9",
                "text": "#ffffff",
                "panel": "rgba(0, 0, 0, 0.72)",
                "border": "rgba(255, 255, 255, 0.28)",
                "banner": "Theme: Monochrome - black and white mode.",
            },
        }

    def _build_background_image_css(self):
        selected_path = None
        for candidate in self.gojo_background_candidates:
            if candidate.exists():
                selected_path = candidate
                break

        if selected_path is None:
            return "", False

        extension = selected_path.suffix.lower()
        if extension not in {".jpg", ".jpeg", ".png", ".webp"}:
            return "", False

        mime_map = {
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".webp": "image/webp",
        }
        mime_type = mime_map[extension]
        image_bytes = selected_path.read_bytes()
        encoded_image = base64.b64encode(image_bytes).decode("utf-8")
        return f"url('data:{mime_type};base64,{encoded_image}') center/cover no-repeat,", True

    def _apply_anime_theme(self, theme_name):
        theme = self.theme_presets.get(theme_name, self.theme_presets["Monochrome"])
        gojo_layer, has_bg_image = self._build_background_image_css()
        app_background = f"{gojo_layer} #050505" if has_bg_image else "linear-gradient(180deg, #050505, #121212)"
        css = Template(
            """
            <style>
            @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Nunito:wght@500;700&display=swap');

            :root {
                --anime-bg-1: $bg1;
                --anime-bg-2: $bg2;
                --anime-bg-3: $bg3;
                --anime-accent: $accent;
                --anime-accent-2: $accent2;
                --anime-text: $text;
                --anime-panel: $panel;
                --anime-border: $border;
            }

            .stApp,
            [data-testid="stAppViewContainer"] {
                background: $app_background;
                color: var(--anime-text);
                font-family: 'Nunito', sans-serif;
            }

            [data-testid="stAppViewContainer"] > .main {
                background: transparent;
            }

            [data-testid="stHeader"] {
                background: rgba(0, 0, 0, 0.2);
            }

            h1, h2, h3 {
                font-family: 'Orbitron', sans-serif;
                letter-spacing: 0.04em;
                color: #ffffff;
                text-shadow: 0 0 10px rgba(255, 255, 255, 0.25);
            }

            [data-testid="stSidebar"] {
                background: rgba(0, 0, 0, 0.78);
                border-right: 1px solid var(--anime-border);
                backdrop-filter: blur(8px);
            }

            [data-testid="stSidebar"] h2,
            [data-testid="stSidebar"] h3,
            [data-testid="stSidebar"] label,
            [data-testid="stSidebar"] p,
            [data-testid="stSidebar"] span,
            .stMarkdown,
            p,
            label,
            span {
                color: var(--anime-text) !important;
            }

            .stSelectbox > div > div,
            .stTextInput > div > div > input {
                background: rgba(255, 255, 255, 0.08) !important;
                border: 1px solid var(--anime-border) !important;
                color: #ffffff !important;
                border-radius: 12px !important;
            }

            [data-testid="stChatMessage"] {
                background: rgba(0, 0, 0, 0.55);
                border: 1px solid rgba(255, 255, 255, 0.22);
                border-radius: 14px;
            }

            [data-testid="stChatInput"] {
                background: rgba(255, 255, 255, 0.06);
                border: 1px solid rgba(255, 255, 255, 0.16);
                border-radius: 14px;
            }

            .anime-banner {
                margin: 0 0 1rem 0;
                padding: 0.9rem 1rem;
                background: rgba(0, 0, 0, 0.58);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 12px;
                color: #ffffff;
                font-weight: 700;
                box-shadow: 0 0 16px rgba(255, 255, 255, 0.15);
                animation: animeGlow 2.8s ease-in-out infinite alternate;
            }

            @keyframes animeGlow {
                0% { transform: translateY(0px); }
                100% { transform: translateY(-2px); }
            }
            </style>
            """
        ).substitute(
            bg1=theme["bg1"],
            bg2=theme["bg2"],
            bg3=theme["bg3"],
            accent=theme["accent"],
            accent2=theme["accent2"],
            text=theme["text"],
            panel=theme["panel"],
            border=theme["border"],
            gojo_layer=gojo_layer,
            app_background=app_background,
        )
        st.markdown(
            css,
            unsafe_allow_html=True,
        )

    def load_streamlit_ui(self):
        st.set_page_config(page_title="🐾"+self.config.get_page_title(), page_icon=self.config.get_page_icon(),layout="wide")

        with st.sidebar:
            st.subheader("Configure your assistant")
            st.caption("Background image paths: assets/... or src/assets/...")
            self.user_controls["llm_choice"] = st.selectbox("Select LLM", options=self.config.get_llm_options(), key="llm_choice")
            self.user_controls["usecase_choice"] = st.selectbox("Select Use Case", options=self.config.get_usecase_options(), key="usecase_choice")
            if self.user_controls["llm_choice"] == "Groq":
                self.user_controls["GROQ_MODEL_OPTIONS"] = st.selectbox("Select Groq Model", options=self.config.get_groq_model_options(), key="groq_model_choice")
                self.user_controls["GROQ_API_KEY"] = st.text_input("Enter Groq API Key", type="password", key="groq_api_key")
                if not self.user_controls["GROQ_API_KEY"]:
                    st.warning("Please enter your Groq API Key to summon responses.")

        self._apply_anime_theme("Monochrome")
        st.header("Anime AI Command Center")
        st.markdown(
            f'<div class="anime-banner">{self.theme_presets["Monochrome"]["banner"]}</div>',
            unsafe_allow_html=True,
        )
        return self.user_controls     
        