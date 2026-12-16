# ==============================================================================
# 0. REQUIRED LIBRARIES & DEPENDENCIES
# ==============================================================================
# --- Standard & Third-Party Libraries ---
import streamlit as st
from crewai import Agent, Task, Crew, Process, LLM

# --- Local Modules & Helper Functions ---
from function import (
    init_state,
    reset_result_state,
    process_file
)


# ==============================================================================
# 1. PAGE CONFIGURATION & SESSION STATE
# ==============================================================================
# --- Page Configuration ---
# Sets the browser tab title, favicon, and overall layout structure for an enterprise feel
st.set_page_config(
    page_title="Auto-README Generator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Main Page UI Header ---
st.title("🚀 Auto-README Generator")
st.markdown(
    """
    **Transform your raw code into CTO-ready documentation in seconds.** Upload your Python scripts (`.py`) or Jupyter Notebooks (`.ipynb`), configure your API Key, 
    and let our AI Architect analyze your codebase to generate a professional, industry-standard `README.md`.
    """
)

# --- Initialize Session State ---
# Ensures state variables exist before the app attempts to render or read them
init_state()


# ==============================================================================
# 2. SIDEBAR CONFIGURATION (CREDENTIALS & CODEBASE)
# ==============================================================================
with st.sidebar:
    st.header("⚙️ Configuration Panel")
    st.markdown("Set up your credentials and upload your project files below.")

    # 1. API Key Setup (Without on_change)
    st.text_input(
        label="🔑 GOOGLE API KEY",
        type="password",
        key="google_api_key",  # Binds input directly to st.session_state.google_api_key
        help="Enter your Gemini/Google AI Studio API Key. This key is securely used in-memory and never stored."
    )

    st.divider()

    # 2. File Uploader Module (Without on_change)
    uploaded_files = st.file_uploader(
        label="📁 Upload Codebase",
        type=["ipynb", "py"],
        accept_multiple_files=True,
        help="Select one or more .py and .ipynb files from your project repository to be analyzed."
    )

    # Dynamic UI feedback based on user upload status
    if not uploaded_files:
        st.warning("⚠️ Please upload at least one .py or .ipynb file to proceed.")
    else:
        st.success(f"✅ {len(uploaded_files)} file(s) successfully loaded and ready for analysis.")

    st.divider()

    # 3. Manual Reset Button (Safest UX approach)
    st.button(
        label="🔄 Reset Application",
        on_click=reset_result_state,
        use_container_width=True,
        help="Clear the generated README so you can generate a new one. Your files and text fields are kept."
    )

    # Sidebar Footer
    st.markdown("---")
    st.caption("Powered by CrewAI & Gemini 3.5 Flash ⚡")


# ==============================================================================
# 3. PROJECT CONTEXT INPUTS & ACTION CONTROLS
# ==============================================================================
# --- Main Page Input: Strategic Business Context ---
st.subheader("📝 Project Context")
st.markdown("Provide the strategic and technical context to guide the AI's documentation generation.")

# Using 'placeholder' keeps the UI clean while providing user guidance without cluttering the labels
business_goal = st.text_area(
    label="1. Business Goal / The 'Why'",
    placeholder="e.g., 'Early detection of stunting to accelerate medical intervention and improve child health outcomes'"
)

quantitative_metrics = st.text_area(
    label="2. Quantitative Metrics",
    placeholder="e.g., 'Reduces manual setup time by 100%, achieves 92% Recall and 88% Accuracy'"
)

known_limitations = st.text_area(
    label="3. Known Limitations & Trade-offs",
    placeholder="e.g., 'Model accuracy may drop on non-urban demographics due to dataset bias; requires pre-configured credentials.json'"
)

# GitHub Repo is strictly optional to accommodate local-only or private enterprise projects
github_repo = st.text_input(
    label="4. GitHub Repo URL (Optional)",
    placeholder="e.g., 'https://github.com/username/repo' or leave blank"
)

# Author details are optional; they are used only in the author footer of the generated README
author_name = st.text_input(
    label="5. Author Name (Optional)",
    placeholder="e.g., 'Jane Doe' or leave blank"
)

author_link = st.text_input(
    label="6. Author Profile Link (Optional)",
    placeholder="e.g., 'https://github.com/username' or leave blank"
)

# --- Action Button & Execution Logic ---
st.markdown("<br>", unsafe_allow_html=True)  # Adds visual breathing room above the primary action button
generate = st.button("🚀 Generate My README", use_container_width=True)

# Validation Logic: Evaluates to True only if all mandatory context fields and files are provided.
# Excludes `github_repo`, `author_name`, and `author_link` as they are explicitly designed to be optional fields.
has_required_inputs = bool(uploaded_files and business_goal and quantitative_metrics and known_limitations)


# ==============================================================================
# 4. EXECUTION ROUTING & MULTI-AGENT AI PIPELINE (CREWAI)
# ==============================================================================
# Triggers the AI pipeline only if all validation checks pass and the user clicks 'Generate'
if has_required_inputs:
    if generate and st.session_state.result is None:

        # 1. API Key Validation
        # Ensures the user has provided credentials before attempting LLM initialization
        api_key = st.session_state.get("google_api_key", "")
        if not api_key:
            st.error("🛑 ACTION FAILED: Please enter your Google API Key in the sidebar first!")
            st.stop()

        # Robust error handling block to gracefully manage external API failures or LLM timeouts
        try:
            # 2. LLM Initialization
            # Secures the Gemini connection using the provided session key
            llm_gemini = LLM(
                model="gemini/gemini-3.5-flash",
                api_key=api_key,
                temperature=0.5
            )

            all_code = ""

            # 3. File Processing & Context Aggregation
            # Iterates through uploaded files and dynamically concatenates their content
            for uploaded_file in uploaded_files:
                file_content = process_file(uploaded_file)

                # Injects structural markers to help the LLM isolate different code files contextually
                all_code += f"--- START OF FILE: {uploaded_file.name} ---\n"
                all_code += f"{file_content}\n"
                all_code += f"--- END OF FILE: {uploaded_file.name} ---\n\n\n"

            # 4. Multi-Agent AI Orchestration (CrewAI Framework)
            # Initializes the CrewAI agents and begins the autonomous analysis process
            with st.spinner("⏳ Processing your codebase and architecting documentation..."):

                # --- 🤖 AGENT DEFINITIONS ---

                # Agent 1: Code Analyzer - Focuses strictly on logical extraction and architectural mapping
                code_reader = Agent(
                    role="Senior Python Code Analyzer",
                    goal="""Analyze the provided Python scripts, understand their core logic, 
                    identify all required dependencies (libraries), extract key features, 
                    and note any environment variables needed. Output a highly structured 
                    technical summary. Furthermore, extract the context and problem being solved 
                    ("The Why"), detail the data preprocessing flow or system architecture 
                    (e.g., ML pipelines, vector search, preventing data leakage), identify any 
                    quantitative metrics or business impact, and note the system limitations or trade-offs.""",
                    backstory="""You are a veteran software engineer and system architect 
                    with 15 years of experience. You excel at reading other people's code 
                    and reverse-engineering complex systems. You can quickly grasp the 
                    architecture and purpose of any Python project. You do not write code; 
                    your sole purpose is to analyze and explain how existing code works 
                    in a clear, technical manner. You have the mindset of a Lead Data Scientist, 
                    always looking for the business context, quantitative evidence of performance, 
                    architectural transparency, and intellectual honesty regarding system limitations.""",
                    verbose=True,
                    allow_delegation=False,
                    llm=llm_gemini
                )

                # Agent 2: Technical Writer - Focuses on formatting the analysis into a CTO-ready Markdown
                markdown_writer = Agent(
                    role="Expert Technical Documentation Writer",
                    goal="""Transform the technical summary provided by the Code Analyzer into 
                    a highly professional, beautiful, and structured README.md file. Ensure 
                    it includes a project title, description, features list, prerequisites, 
                    installation steps, and usage guide. Additionally, it must include a section 
                    for 'Context and Problem', a detailed 'Architecture & Preprocessing Flow', 
                    'Quantitative Metrics & Business Impact', placeholders for 'Live Demo & Visuals' 
                    (screenshots/GIFs), and a section acknowledging 'System Limitations'. This README 
                    must be industry-standard and production-ready to attract CTOs and technical recruiters.""",
                    backstory="""You are a meticulous technical writer who takes pride in 
                    creating the best open-source documentation on GitHub. You know exactly 
                    how to use Markdown features like headers, code blocks, lists, and emojis 
                    to make a README shine. You always ensure the documentation is incredibly 
                    easy to read for both beginners and senior developers. You never hallucinate 
                    features that aren't in the code. You understand that a strong README goes 
                    beyond a mere installation manual; it is an architecture and business impact 
                    document that speaks with hard numbers, translates technical metrics into 
                    business value, and provides crystal clear reproduction instructions.""",
                    verbose=True,
                    allow_delegation=False,
                    llm=llm_gemini
                )

                # --- 📝 TASK DEFINITIONS ---

                # Task 1: Code Analysis & Context Integration
                # Forces the Code Analyzer agent to merge raw codebase logic with the developer's real-world business metrics
                reading_task = Task(
                    description=f"""
                    Thoroughly read and analyze the following Python codebase:

                    {all_code}

                    CRITICAL CONTEXT FROM THE DEVELOPER (DO NOT HALLUCINATE, USE THESE EXACT FACTS):
                    - Business Goal & The "Why": {business_goal}
                    - Final Metrics / Performance Achieved: {quantitative_metrics}
                    - Known System Limitations: {known_limitations}

                    Your task:
                    1. Extract the core logic, architecture, and required dependencies from the code.
                    2. Merge your technical analysis with the developer's business context provided above.
                    3. Explain exactly how the codebase architecture solves the specific business goal.
                    4. Identify STATIC ARCHITECTURAL LIMITATIONS purely from reading the code (e.g., in-memory storage, lack of async) and combine them with the developer's known limitations.
                    """,
                    expected_output="""A highly structured, detailed technical summary document that 
                    maps the codebase architecture to the business goals, includes the exact quantitative 
                    metrics provided, and clearly notes system limitations (explicitly dividing them into Architectural Trade-offs and Runtime Limitations).""",
                    agent=code_reader
                )

                # Task 2: README.md Generation
                # Instructs the Technical Writer agent to format the factual summary from Task 1 into a highly visual, CTO-ready document
                writing_task = Task(
                    description=f"""
                    Using the comprehensive technical summary provided by the Code Analyzer, draft a 
                    production-ready, industry-standard README.md file.

                    CRITICAL CONTEXT:
                    - GitHub Repository URL: {github_repo}
                    - Author Name: {author_name}
                    - Author Profile Link: {author_link}

                    You MUST structure the document with the following sections (IN THIS EXACT ORDER):
                    1. 🚀 Project Title (H1) - DO NOT hyperlink the main title. If a GitHub Repository URL is provided, DO NOT print the raw URL anywhere in the top section, and DO NOT write the literal text "GitHub Repository:". ONLY use the provided GitHub URL to generate the `git clone` and `cd <repository-name>` commands in the Installation & Usage section.
                    2. 🏷️ Tech Stack Badges (Generate visually appealing shields.io badges for the main technologies used. STRICT RULE: You MUST use the `style=flat` parameter. NEVER use `style=for-the-badge` or other bulky styles. Example: `![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat&logo=python&logoColor=white)`). DO NOT create a section header for badges, place them IMMEDIATELY under the main project title.
                    3. 📌 Overview (Write the Executive Summary here. DO NOT use the word "TL;DR").
                    4. 🎯 Context & Problem Statement (The "Why" and Business Impact)
                    5. 📊 Quantitative Metrics (Highlighting the performance numbers)
                    6. 📷 Screenshots & Demo (Create standard Markdown image syntax. Format EXACTLY like this example:
                       ### 1. Landing Interface
                       ![Home UI](assets/home_ui.png)  
                       *Add a highly descriptive italicized caption explaining the feature here.*)
                    7. ⚙️ Architecture & Data Flow (How it works under the hood. MUST include a simple `mermaid` flowchart diagram illustrating the data flow).
                    8. 💻 Installation & Reproduction Steps (Requirements, CLI commands, setup)
                    9. ⚠️ System Limitations & Future Work (CRITICAL: You must explicitly detail both 'Architectural Limitations' from the code analysis and 'Runtime Limitations' from the developer).
                    10. 👨‍💻 Author Footer (Add a horizontal rule `---` at the very bottom. If an Author Name is provided, follow it with `**Author:** [Author Name](Author Profile Link)`, and if no Author Profile Link is provided, write the name without a link. If NO Author Name is provided, DO NOT write any author line and DO NOT invent a name. Finish with a specialized short quote).

                    Formatting Rules:
                    - ALWAYS use `#` for the main title and `##` for main sections. DO NOT use `===` or `---` for headers.
                    - EMOJI ENHANCEMENT RULE: Enhance readability and visual appeal by injecting relevant emojis into ALL sub-headers (H3/H4) and key bullet points (e.g., `### 🔐 Core Components:` or `#### 🤖 1. get_token.py`). Make the document look lively but keep it highly professional.
                    - VISUAL LAYOUT STRICT RULE: The top of the file MUST flow exactly like this: H1 Title -> Badges -> `## 📌 Overview`.
                    - MERMAID DIAGRAM STRICT RULE (SHAPE & SAFETY): You are encouraged to use various node shapes: `[]` (rectangle), `()` (rounded), `{{}}` (diamond for decisions), or `[()]` (database). HOWEVER, to prevent GitHub parsing errors, you MUST wrap the inner text of EVERY node with DOUBLE QUOTES. Correct Example: `A["Load Data"] --> B{{"Is Valid?"}} --> C("Init (open=False)")`. Incorrect Example: `A(Load Data) --> B{{Is Valid?}}`.
                    - MERMAID DISCLAIMER RULE: Immediately below the Mermaid diagram, you MUST add a small, italicized disclaimer note. Example: "*Note: This architecture diagram is AI-generated using Mermaid.js. If you encounter rendering issues on certain platforms, minor manual syntax adjustments (e.g., escaping special characters or fixing subgraph IDs) may be required.*"
                    - COMPREHENSIVE DETAIL (CRITICAL): Write with deep, exhaustive detail. Do not skim the surface. When explaining the Architecture & Data Flow, provide a deep dive into the mechanics and the 'WHY' behind the engineering choices, exactly like a CTO explaining a complex system.
                    - SCREENSHOT FORMAT STRICT RULE: All image paths in the Screenshots & Demo section MUST strictly use the `.png` extension. NEVER hallucinate `.gif` or other formats.
                    - GITHUB LINK STRICT RULE: This README is already intended for GitHub. You MUST NOT print the literal '{github_repo}' link anywhere in the body text.
                    - DO NOT hallucinate any dummy metrics; strictly use the facts provided in the summary.
                    - STRICT RULE: DO NOT wrap your entire output in ```markdown or ``` tags. Output the RAW Markdown text directly.
                    """,
                    expected_output="""A complete, highly detailed, professional, and visually appealing README text 
                    formatted in Markdown, ready to be pushed to GitHub, explicitly without enclosing markdown code block tags.""",
                    agent=markdown_writer
                )

                # --- 🏭 CREW ASSEMBLY & EXECUTION ---

                # Assembles the agents and tasks into a cohesive pipeline executing in strict sequence
                markdown_crew = Crew(
                    agents=[code_reader, markdown_writer],
                    tasks=[reading_task, writing_task],
                    process=Process.sequential
                )

                # Triggers the AI pipeline and saves the final markdown string into the session state
                final_result = markdown_crew.kickoff()
                st.session_state.result = str(final_result)

        # --- EXCEPTION HANDLING & ERROR ROUTING ---
        # Catches failures during the AI generation pipeline (e.g., API limits, network issues, or parsing faults).
        except Exception as e:
            error_type = type(e).__name__
            error_msg = str(e)

            # Hybrid Validation: Inspects both the Python exception class and the underlying HTTP response message
            if error_type in ["InvalidAPIKey", "DefaultCredentialsError"] or "API_KEY_INVALID" in error_msg or ("400" in error_msg and "api key" in error_msg.lower()):
                st.error("🔑 Authentication Error: The Google API Key provided is invalid. Please check your key in the sidebar and try again.")

            elif error_type == "ResourceExhausted" or "429" in error_msg or "quota" in error_msg.lower():
                st.warning("⏱️ Quota Exceeded: The Google AI API rate limit has been reached. Please wait a moment before trying again.")

            elif error_type in ["InternalServerError", "ServiceUnavailable"] or "500" in error_msg or "503" in error_msg:
                st.error("🌐 Server Error: Google AI servers are currently unavailable. Please try again later.")

            elif error_type == "OutputParserException":
                st.error("🧠 Formatting Error: The AI successfully analyzed the code but failed to format the markdown correctly. Please try clicking Generate again.")

            else:
                # Fallback Guard: Captures and displays any uncaught anomalies along with their strict class types for easier debugging
                st.error(f"⚠️ An unexpected system fault occurred [{error_type}]:\n\n{error_msg}")

    # --- Application State Management (Inner Level) ---
    # Prevents unnecessary re-runs if the user clicks the button when a result already exists
    elif generate and st.session_state.result is not None:
        st.toast("⚠️ README already generated. Please upload new files or modify context, then click Reset.", icon="ℹ️")

    # Prompts action when all fields are filled but the generate button hasn't been clicked yet
    elif not generate and st.session_state.result is None:
        st.info("💡 All required fields are filled. Click '🚀 Generate My README' to start the AI analysis.")

# --- Application State Management (Outer Level) ---
# Handles UI feedback when mandatory inputs are still missing
else:
    # Error triggers if the user attempts to generate without completing the required form
    if generate:
        st.error("⚠️ Action Required: Please fill in all mandatory context fields (1, 2, 3) and upload your codebase before generating.")

    # Peaceful waiting state when the user first opens the app or is actively filling out the form
    else:
        st.info("⏳ Awaiting input. Please complete the configuration in the sidebar and context fields above.")


# ==============================================================================
# 5. OUTPUT PRESENTATION & DOWNLOAD MODULE
# ==============================================================================
# Safely triggers the rendering of the generated Markdown content outside the main execution loop so it survives page reruns
if st.session_state.get("result") and st.session_state.result is not None:
    try:
        # --- UI DISPLAY & DOWNLOAD ---
        st.success("✅ Your README is ready!")

        # UI Tabs: Toggle between rendered preview and raw Markdown.
        tab1, tab2 = st.tabs(["👁️ Preview Rendered Content", "💻 Raw Markdown"])

        with tab1:
            # Rendered Markdown preview
            st.markdown(str(st.session_state.result))

        with tab2:
            # Raw text for easy copying
            st.code(str(st.session_state.result), language="markdown")

        # Download button for the generated .md file
        st.download_button(
            label="⬇️ Download README.md",
            data=str(st.session_state.result),
            file_name="README.md",
            mime="text/markdown",
            use_container_width=True
        )

    # --- EXCEPTION HANDLING & ERROR ROUTING ---
    # Catches failures during the UI rendering phase.
    except Exception as e:
        error_type = type(e).__name__
        error_msg = str(e)

        # Hybrid Validation: Inspects both the Python exception class and the underlying string message
        if error_type == "TypeError" or "type" in error_msg.lower():
            st.error(f"⚠️ Type Mismatch: Expected a string but received an invalid data type. Details: {error_msg}")

        elif error_type in ["UnicodeEncodeError", "UnicodeDecodeError"] or "encode" in error_msg.lower() or "decode" in error_msg.lower():
            st.error("🧩 Encoding Error: The generated Markdown contains invalid characters. Please reset and try again.")

        elif error_type == "AttributeError" or "attribute" in error_msg.lower():
            st.error("⚙️ System Fault: Invalid session state attribute accessed. Please refresh the page.")

        else:
            # Fallback Guard: Captures and displays any uncaught anomalies along with their strict class types
            st.error(f"⚠️ An unexpected rendering error occurred [{error_type}]:\n\n{error_msg}")
