# 🚀 Auto-README Generator

![Python](https://img.shields.io/badge/Python-3.11%20to%203.13-blue?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![CrewAI](https://img.shields.io/badge/CrewAI-0769AD?style=flat&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Gemini%203.5%20Flash-4285F4?style=flat&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://crewai-auto-readme-generator.streamlit.app/)

## 📌 Overview

The **Auto-README Generator** is a Streamlit web application that writes a complete `README.md` for a Python project. The developer uploads Python scripts (`.py`) and Jupyter Notebooks (`.ipynb`), writes a short **project context** (the business goal, the quantitative metrics, and the known limitations), and clicks one button. A **multi-agent AI system built with CrewAI and Google Gemini 3.5 Flash** then reads the code, combines it with the context, and produces a structured, industry-style README in Markdown. The result is shown as a rendered preview and as raw Markdown, and it can be downloaded as `README.md`.

Two agents work one after the other. The first, a **Senior Python Code Analyzer**, reads the code and the context and writes a technical summary. The second, an **Expert Technical Documentation Writer**, turns that summary into the final README by following a strict list of sections and formatting rules. The goal is to cut the time that is normally spent on documentation, while keeping the facts under the control of the developer, because the numbers and the limitations come from the context that the developer types in.

An *agent* is a language model that has a role, a goal, and a way of working. A *crew* is a group of agents that work through a list of tasks. CrewAI is the Python framework that defines these agents, tasks, and crews.

> 💡 The generated README is a **draft**. A language model writes it, so always read it, correct it, and add your own screenshots before you publish it. See the checklist in the section "Reviewing the Generated README".

> 🔗 **Try it live:** [Auto-README Generator on Streamlit Cloud](https://crewai-auto-readme-generator.streamlit.app/). You will need your own Google Gemini API key.

### ✨ At a Glance
* 📂 **Upload several files at once.** Upload one or many `.py` and `.ipynb` files. Their contents are joined into one block with clear start and end markers for each file, so the AI can tell the files apart.
* 📓 **Notebook aware.** For notebooks, the code cells and the Markdown cells are read separately and labeled, so the AI sees both the logic and the explanation of the developer.
* 📝 **Context from the developer.** Three mandatory fields (business goal, metrics, limitations) and three optional fields (GitHub URL, author name, author profile link) put the real facts into the prompt. The agents are told to use these exact facts and not to invent numbers.
* 🤖 **Two specialized agents.** An analyzer reads, and a writer formats. They run in a fixed order.
* 👁️ **Preview, copy, and download.** The result appears in a rendered tab and in a raw Markdown tab, with a **⬇️ Download README.md** button.
* 🛡️ **Friendly error messages.** Problems with files, the API key, the quota, the server, or the output format are shown as clear messages.
* 🔑 **Bring your own key.** The Google API key is typed into a masked field and kept only in the session of the browser tab.

---

## 🎯 Context & Problem Statement

Technical documentation is often a bottleneck. It takes valuable developer time, and it easily becomes outdated. Writing a `README.md` that explains both the technical architecture and the business value of a project is slow and tends to be inconsistent from one project to the next.

### 📉 The Problems
1. **Writing a good README takes hours.** A README with a clear overview, architecture, installation steps, and limitations needs time that many developers would rather spend on code.
2. **READMEs are inconsistent.** Each project ends up with a different structure and a different level of detail.
3. **Business value is easy to forget.** A README that only lists installation commands does not show why the project exists or what it achieves.
4. **Limitations are often left out.** Honest documentation of the trade-offs makes a project more trustworthy, but it is the part that is skipped most often.
5. **Notebooks are hard to summarize.** Code cells and explanation cells are mixed, and the structure is stored as JSON.

### 💡 The Solution
1. 🤖 **Addressing the time cost.** Two agents read the code and write the README in one run.
2. 📐 **Addressing the inconsistency.** The writer agent follows a fixed list of ten sections in a fixed order, with fixed rules for badges, diagrams, and screenshots.
3. 🎯 **Addressing the business value.** The mandatory "Business Goal" and "Quantitative Metrics" fields are placed into the prompt as the facts that must be used.
4. ⚠️ **Addressing the limitations.** The "Known Limitations" field is mandatory, and the analyzer adds limitations that it finds by reading the code, so the README has an honest limitations section.
5. 📓 **Addressing notebooks.** Notebook cells are extracted and tagged as `[CODE CELL]` or `[TEXT CELL / MARKDOWN]`.

### 🧩 Problem, Solution, and Where It Lives in the Code

| Problem | How the app addresses it | Where to find it |
| :--- | :--- | :--- |
| Writing takes hours | Two-agent CrewAI pipeline | Section 4 of `app.py` |
| Inconsistent structure | Strict section list and formatting rules in the writer's prompt | `writing_task` in section 4 of `app.py` |
| Business value is missing | Mandatory context fields placed in the analyzer's task | Section 3 and `reading_task` in `app.py` |
| Limitations are skipped | Mandatory limitations field, plus limitations found in the code | `reading_task` in `app.py` |
| Notebooks are hard to read | Cell extraction with labels | `extract_ipynb_content` in `function.py` |

---

## 📊 Quantitative Metrics & Business Impact

The figures below are the estimates that the developer gave as context for this project. They are **not measured benchmarks**, and they should be read as such.

* **⏱️ Time reduction (developer's estimate):** The developer estimates that the setup time of a README drops by up to **95%**, from hours of manual work to a task that takes under a minute of waiting for the pipeline to finish. The actual time of one run depends on the size of the code, the speed of the Gemini API, and the network.
* **🤖 Two-node AI pipeline:** The work is split between two agents, a Code Analyzer and a Technical Writer, that run in sequence. The writer receives a strict list of sections and formatting rules, so the structure of the output is very consistent. Because a language model writes the text, the app cannot *guarantee* that every rule is followed in every run, and the app shows a message when the output cannot be formatted.
* **📚 Multi-file context:** The app joins the content of several `.py` and `.ipynb` files into one context block, so the analyzer can describe a whole project and not only one script.

---

## 📷 Screenshots & Demo

This section shows the app in three screenshots: the main page with a filled form, the generated README, and the configuration sidebar.

### 1. 🏡 Main Page with a Filled Form
![Home UI](assets/home_ui.png)  
*The app after the API key was entered, two files were uploaded, and the project context was filled in. The sidebar shows the **Configuration Panel** with a masked **Google API Key**, the **Upload Codebase** uploader (limit 200 MB per file, `.ipynb` and `.py` only), the two uploaded files (`function.py` and `app.py`), and a green message that says that 2 files are loaded and ready. The main area shows the title, the introduction, and the **Project Context** section with the three text areas "Business Goal / The 'Why'", "Quantitative Metrics", and "Known Limitations & Trade-offs" already filled in. The optional fields (GitHub URL, author name, and author profile link) and the generate button are below the visible part of the screenshot.*

### 2. 📝 Generated README Preview
![Generated README](assets/generated_readme.png)  
*The result of a run. The app shows two tabs, **👁️ Preview Rendered Content** and **💻 Raw Markdown**. The visible part is the rendered README that the agents wrote for this project: the title, a row of badges, the Overview, the Context & Problem Statement, and the start of the Quantitative Metrics section. It also shows why a review is needed: this draft shows a "Python 3.8+" badge and a LangChain badge, while the app really needs Python 3.11 or newer and does not import LangChain directly.*

### 3. ⚙️ Configuration Sidebar
![Configuration Sidebar](assets/sidebar_config.png)  
*A close-up of the sidebar. From top to bottom: the **Configuration Panel** heading with a short instruction, the masked **GOOGLE API KEY** field with its show/hide eye icon, the **Upload Codebase** uploader with two files listed (each with a remove button), the green status message "2 file(s) successfully loaded and ready for analysis.", the **🔄 Reset Application** button, and a footer line that names CrewAI and Gemini.*

---

## ⚙️ Architecture & Data Flow

The Auto-README Generator is a single Streamlit application. The Streamlit page collects the input and shows the output, a small set of helper functions reads the uploaded files, and a CrewAI crew calls Google Gemini to analyze the code and write the README.

### 🌐 High-Level System Architecture

1.  **Presentation Layer (Streamlit, `app.py`):** The user-facing page. It collects the API key, the files, and the four context fields, validates the input, and shows the generated README with its download button.
2.  **Application Layer (CrewAI orchestration in `app.py`, helpers in `function.py`):** It reads the uploaded files, joins their content, creates the two agents and their tasks, and runs the crew. It also keeps the generated result in the session state of the page.
3.  **Intelligence Layer (Google Gemini through CrewAI's native Gemini provider):** The language model that does the analysis and the writing. The app creates it with `crewai.LLM(model="gemini/gemini-3.5-flash", api_key=..., temperature=0.5)`. The Google GenAI software kit (`google-genai`) that this provider needs is installed together with `langchain-google-genai`, which is why that package is listed in `requirements.txt`.

```mermaid
flowchart TD
    A["User enters API key, uploads .py and .ipynb files, fills the context fields"] --> B{"Files and fields 1 to 3 complete?"}
    B -- "No" --> C["Show waiting message or Action Required error"]
    B -- "Yes" --> D["User clicks Generate My README"]
    D --> E{"API key entered?"}
    E -- "No" --> F["Show ACTION FAILED error and stop"]
    E -- "Yes" --> G["Create Gemini model with crewai.LLM"]
    G --> H["Read each file and join the content with START and END markers"]
    H --> I["Agent 1: Senior Python Code Analyzer writes the technical summary"]
    I --> J["Agent 2: Expert Technical Documentation Writer writes the README"]
    J --> K["Save the result in session state"]
    K --> L["Show rendered preview, raw Markdown, and the download button"]
    L --> M["Reset Application clears the result"]
    M --> A
```
*Note: This architecture diagram is AI-generated using Mermaid.js. If you encounter rendering issues on certain platforms, minor manual syntax adjustments (e.g., escaping special characters or fixing subgraph IDs) may be required.*

### 🔐 Core Components: A Deep Dive

#### 1. 🖥️ Streamlit Application (`app.py`)

The `app.py` file is the user interface and the orchestrator of the AI pipeline. It has six numbered sections (0 to 5) in the code.

*   **Page configuration:** The page has the title "Auto-README Generator", a rocket icon, a **wide** layout, and an expanded sidebar. The page heading and an introduction explain what the app does.
*   **Session state:** `init_state()` creates `st.session_state.result`, which holds the generated README (or `None`). The result must live in session state because Streamlit runs the whole script again after every click, including a click on the download button.
*   **Sidebar (Configuration Panel):**
    *   **🔑 GOOGLE API KEY:** A masked password field. The text is stored in `st.session_state.google_api_key`. Its help text says that the key is used in memory and never stored.
    *   **📁 Upload Codebase:** A file uploader that accepts several `.py` and `.ipynb` files. A yellow warning appears while no file is uploaded, and a green message that counts the files appears when at least one is uploaded.
    *   **🔄 Reset Application:** Clears the generated README only. It does **not** clear the uploaded files, the text fields, or the API key. Details are in the section "What Each Action Does".
    *   **Footer:** A caption that names CrewAI and Gemini.
*   **Project context (main page):** Six inputs, three mandatory and three optional.
    *   `1. Business Goal / The 'Why'` (mandatory): The reason that the project exists.
    *   `2. Quantitative Metrics` (mandatory): The numbers that describe the result.
    *   `3. Known Limitations & Trade-offs` (mandatory): The honest limits of the project.
    *   `4. GitHub Repo URL (Optional)`: Used only to build the `git clone` and `cd` commands in the installation section of the generated README. The prompt forbids printing the raw link anywhere else.
    *   `5. Author Name (Optional)`: The name that appears in the author footer of the generated README. When it is empty, the README has no author line, and the prompt forbids inventing a name.
    *   `6. Author Profile Link (Optional)`: The link that is attached to the author name. When it is empty, the name is written without a link.
*   **Action button and validation:** The **🚀 Generate My README** button starts the pipeline. A variable called `has_required_inputs` is true only when at least one file is uploaded and fields 1, 2, and 3 are not empty. The page shows a different message for each situation: a waiting message, a "ready to generate" message, or an error when the user clicks while something is missing.
*   **Model creation:** After validation and an API key check, the app creates the model with `crewai.LLM`, using `gemini/gemini-3.5-flash` and a temperature of `0.5`.
*   **File processing loop:** For each uploaded file, `process_file()` returns the text. The app adds it to one big string, `all_code`, between `--- START OF FILE: name ---` and `--- END OF FILE: name ---` markers.
*   **CrewAI orchestration:**
    *   **Agent definitions:** `code_reader` (Senior Python Code Analyzer) and `markdown_writer` (Expert Technical Documentation Writer). Both use the same Gemini model, have delegation turned off, and print their progress to the terminal (`verbose=True`).
    *   **Task definitions:** `reading_task` gives the analyzer the code and the developer's facts, and asks for a technical summary that maps the architecture to the business goal and separates the limitations into "Architectural Trade-offs" and "Runtime Limitations". `writing_task` gives the writer the summary and the GitHub URL, and asks for the README in a strict structure.
    *   **Crew assembly:** A `Crew` runs the two tasks in strict order (`Process.sequential`). `kickoff()` starts the work and returns the final text, which is saved in `st.session_state.result`.
*   **Error handling:** Errors in the pipeline are caught and shown as friendly messages (see "Messages & Troubleshooting").
*   **Output presentation:** The result is shown under a green "Your README is ready!" message in two tabs, a rendered preview and a raw Markdown code block that has a copy button, and below them a **⬇️ Download README.md** button. Errors in this part are caught too.

#### 2. 🛠️ Helper Functions (`function.py`)

*   **`init_state()`:** Creates `st.session_state.result` as `None` when the page opens for the first time.
*   **`reset_result_state()`:** Sets `st.session_state.result` back to `None`. It is the callback of the **Reset Application** button.
*   **`process_file(uploaded_file)`:** Saves the uploaded bytes to a temporary file on the server, checks the extension, and sends the file to the right reader: `extract_python_content` for `.py` and `extract_ipynb_content` for `.ipynb`. An unsupported extension is skipped with a warning. The temporary file is always deleted in a `finally` block, even when reading fails.
*   **`extract_ipynb_content(filename)`:** Reads the notebook with `nbformat` (UTF-8, notebook format version 4) and walks through its cells. Code cells become `### [CODE CELL]` blocks, and Markdown cells become `### [TEXT CELL / MARKDOWN]` blocks. Only the source of each cell is used. The outputs of the cells and cells of other types are not included.
*   **`extract_python_content(filename)`:** Reads the raw text of a `.py` file in UTF-8.

Both readers catch their own errors, show an error message, and return an empty string, so one bad file does not stop the others.

### 🧱 The Writer's Rules (What the README Must Contain)

The prompt of `writing_task` tells the writer to produce these ten parts, **in this exact order**:
1. 🚀 The project title as an H1 (without a link).
2. 🏷️ Tech stack badges from shields.io, in `style=flat`, placed directly under the title without a header.
3. 📌 Overview (the executive summary, without the words "TL;DR").
4. 🎯 Context & Problem Statement (the "Why" and the business impact).
5. 📊 Quantitative Metrics (the performance numbers).
6. 📷 Screenshots & Demo, with image paths that use the `.png` extension, in the format `![Home UI](assets/home_ui.png)` followed by an italic caption.
7. ⚙️ Architecture & Data Flow, with a `mermaid` flowchart whose node texts are all wrapped in double quotes, and an italic disclaimer under the diagram.
8. 💻 Installation & Reproduction Steps.
9. ⚠️ System Limitations & Future Work, with both "Architectural Limitations" (from the code) and "Runtime Limitations" (from the developer).
10. 👨‍💻 An author footer with a horizontal rule, built from the optional author name and link (no author line when the name is empty), followed by a short quote.

Other rules in the prompt: use `#` and `##` for headers, add emojis to sub-headers and key bullet points, write in deep detail and explain the reasons behind engineering choices, do not invent metrics, do not print the raw GitHub URL, and do not wrap the whole output in a Markdown code fence.

### 📦 Required Dependencies

*   **Standard Python libraries:**
    *   `os`: File paths and the cleanup of temporary files.
    *   `tempfile`: Temporary files for the uploaded content.
*   **Third-party libraries (all four are in `requirements.txt`):**
    *   `streamlit`: The framework that builds the web page.
    *   `crewai`: The multi-agent framework with agents, tasks, crews, and the `LLM` class.
    *   `langchain-google-genai`: Not imported by the app. It is listed because it installs the Google GenAI software kit (`google-genai`) that CrewAI's native Gemini provider needs. Without that kit, creating the model fails with a message that the Google Gen AI native provider is not available.
    *   `nbformat`: Reads Jupyter Notebook files.

### 🔑 Environment Variables & API Keys

*   **`GOOGLE_API_KEY`:** A mandatory credential for the Gemini API. The app does not read it from an environment variable or a `.env` file. The user types it into the masked field in the sidebar, and it is kept in `st.session_state.google_api_key`. The app checks that the key is not empty when the user clicks **Generate My README**, and it stops with an error when it is empty.
*   **CrewAI telemetry:** CrewAI is a third-party framework with its own anonymous usage telemetry. Its source code names the environment variable `OTEL_SDK_DISABLED` as the telemetry opt-out. Set it (for example `OTEL_SDK_DISABLED=true`) before starting the app if you want to turn the telemetry off.

---

## 🧭 How It Works

1.  **Setup:** The user enters a Google API key in the sidebar.
2.  **Upload:** The user uploads one or more `.py` or `.ipynb` files.
3.  **Context:** The user fills the three mandatory fields, and optionally the GitHub URL.
4.  **Generate:** The user clicks **🚀 Generate My README**. The app checks the input and the key.
5.  **Analyze:** The first agent reads the code and the context and writes the technical summary.
6.  **Write:** The second agent turns the summary into the README.
7.  **Review:** The README appears in the preview and raw tabs, and the user downloads it.

### 🔎 The Workflow in Detail

**Before the button is clicked**
1.  **Page state.** The app shows a yellow warning in the sidebar while no file is uploaded, and a green message with the file count after files are uploaded.
2.  **Main page message.** While something is missing, the page shows "Awaiting input". When the files and the three mandatory fields are filled, it shows "All required fields are filled. Click Generate".

**After the button is clicked**
1.  **Missing input.** If a file or one of the three mandatory fields is missing, the page shows an "Action Required" error.
2.  **Missing key.** If everything is filled but the API key is empty, the page shows an "ACTION FAILED" error and the script stops.
3.  **Existing result.** If a README was already generated and not reset, the click does nothing but show a message that asks the user to reset first.
4.  **Model.** The app creates the Gemini model with the key.
5.  **Files.** Each file is read and added to the combined text with start and end markers.
6.  **Crew.** Under the spinner "Processing your codebase and architecting documentation...", the crew runs the analysis task and then the writing task.
7.  **Result.** The final text is saved in session state and shown in the two tabs with the download button.

### 🔁 What Each Action Does

| Action | Generated README | Uploaded files | Text fields | API key |
| :--- | :--- | :--- | :--- | :--- |
| **Generate My README** (no result yet) | Created and shown | Kept | Kept | Kept |
| **Generate My README** (result exists) | Kept (only a message appears) | Kept | Kept | Kept |
| **Reset Application** | Cleared | Kept | Kept | Kept |
| **Download README.md** | Kept (the page reruns, and the README survives because it is in session state) | Kept | Kept | Kept |
| **Refresh the page** | Lost | Lost | Lost | Lost |

After **Reset Application**, the page still holds your files and text, so you can change the context and click **Generate My README** again without typing everything again.

### 🗃️ Session State Reference

| Item | What it holds | Why it exists |
| :--- | :--- | :--- |
| `result` | The generated README as text, or `None` | Keeps the README on the screen after reruns such as a click on the download button |
| `google_api_key` | The text in the API key field | Gives the model creation the key |

### 🧭 Interface Walkthrough
The page uses a wide layout with the sidebar expanded. The browser tab is titled "Auto-README Generator" with a rocket icon.

**Sidebar (⚙️ Configuration Panel)**
* The short instruction "Set up your credentials and upload your project files below."
* **🔑 GOOGLE API KEY:** The masked field with a help tooltip.
* **📁 Upload Codebase:** The uploader for `.ipynb` and `.py` files (several at once), with a help tooltip.
* The status message under the uploader (yellow warning or green success).
* **🔄 Reset Application:** The reset button, with a help tooltip.
* The footer caption.

**Main area**
* **Title and introduction:** The heading "Auto-README Generator" and a paragraph that explains the idea.
* **📝 Project Context:** The three mandatory text areas and the three optional fields (GitHub URL, author name, and author profile link).
* **🚀 Generate My README:** The full-width action button.
* **Messages:** The info, error, warning, and toast messages that guide the user.
* **Output:** The success message, the two tabs, and the download button, after a run.

---

## 📦 Installation & Reproduction Steps

### 📋 Prerequisites
* **Python 3.11 to 3.13.** CrewAI supports Python 3.10 to 3.13, and the current versions of Streamlit and `langchain-google-genai` need 3.11 or newer.
* **Google Gemini API key:** Create one in Google AI Studio. The free tier has rate limits.
* **Internet connection:** The app calls the Gemini API.

### 🚀 Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/viochris/auto-readme-generator.git
    ```
2.  **Go into the project folder:**
    ```bash
    cd auto-readme-generator
    ```
3.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    # On Windows
    .\venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```
4.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    The file lists four packages and does **not** pin their versions: `streamlit`, `crewai`, `langchain-google-genai`, and `nbformat`. pip installs the newest versions that fit together. At the time of the last check, these were `crewai` 1.15.52, `streamlit` 1.68.0, `langchain-google-genai` 4.6.0, and `nbformat` 5.11.1. If a later release breaks the app, install these versions to get the tested setup:
    ```bash
    pip install crewai==1.15.52 streamlit==1.68.0 langchain-google-genai==4.6.0 nbformat==5.11.1
    ```
5.  **(Optional) Turn off CrewAI telemetry:**
    ```bash
    # On Windows (PowerShell)
    $env:OTEL_SDK_DISABLED="true"
    # On macOS/Linux
    export OTEL_SDK_DISABLED=true
    ```

> ℹ️ **Note:** `app.py` imports its helpers from `function.py`, so keep both files in the same folder.

### ▶️ Usage

1.  **Run the application:**
    ```bash
    streamlit run app.py
    ```
2.  **Open it in the browser:** Streamlit usually opens `http://localhost:8501` by itself.
3.  **Enter your Google API key** in the sidebar.
4.  **Upload your files:** Select your `.py` scripts and `.ipynb` notebooks. Upload all the files that matter for the README.
5.  **Fill in the context:** Complete "Business Goal / The 'Why'", "Quantitative Metrics", and "Known Limitations & Trade-offs". Add the GitHub URL if you want the clone commands, and the author name and link if you want an author line in the footer.
6.  **Click "🚀 Generate My README".** Wait while the spinner runs. It can take a while, because two agents work one after the other.
7.  **Review and download:** Read the preview, copy the raw Markdown, or download `README.md`.
8.  **Generate again if needed:** Change the context, click **🔄 Reset Application**, and click **Generate My README** again. Without the reset, a second click only shows a message.

### 🗂️ Project Structure

```text
auto-readme-generator/
├── app.py                # Streamlit page, validation, CrewAI agents and tasks, output
├── function.py           # Session state helpers and file reading functions
├── requirements.txt      # Python dependencies
├── assets/               # Screenshots used in this README
│   ├── home_ui.png
│   ├── generated_readme.png
│   └── sidebar_config.png
└── README.md
```

---

## ✍️ Writing Good Context

The agents use your context as facts, so the quality of the README depends on it.

* **Business Goal / The 'Why':** Say what problem the project solves and for whom. Example: *"Early detection of stunting to accelerate medical intervention and improve child health outcomes."*
* **Quantitative Metrics:** Give the real numbers and say how they were measured. Example: *"Reduces manual setup time by 100%, achieves 92% Recall and 88% Accuracy."* Do not write a number that you cannot support, because the agents are told to use your exact facts.
* **Known Limitations & Trade-offs:** Be honest. Example: *"Model accuracy may drop on non-urban demographics due to dataset bias; requires pre-configured credentials.json."* The analyzer also adds limitations that it finds in the code.
* **GitHub Repo URL:** Fill it in when you want the correct `git clone` and `cd` commands.
* **Author Name and Author Profile Link:** Fill them in when you want an author line at the bottom of the README. Leave them empty when you do not want one.
* **Upload the right files:** Upload the main scripts and notebooks of the project. Files that are not uploaded cannot be described.

### ✅ Reviewing the Generated README
Before you publish the output, check these points:
* **Badges and versions.** Compare the Python version and the libraries with your real `requirements.txt`.
* **Screenshots.** The prompt uses `assets/home_ui.png`-style paths. Replace them with the names of your own images, and add the images to the `assets` folder.
* **Metrics.** Make sure every number is a number that you provided.
* **Mermaid diagram.** Open the preview on GitHub. A diagram can need a small syntax fix.
* **Author line.** If you left the author fields empty, the README has no author line, so add your own. If you filled them in, check that the name and the link are correct.
* **Claims.** Remove any sentence that promises more than the code does.

---

## 🔔 Messages & Troubleshooting

### 📋 Messages on the Page
| Message | Meaning |
| :--- | :--- |
| ⚠️ Please upload at least one .py or .ipynb file to proceed. (sidebar) | No file is uploaded yet. |
| ✅ *N* file(s) successfully loaded and ready for analysis. (sidebar) | The files are in the uploader. |
| ⏳ Awaiting input. Please complete the configuration in the sidebar and context fields above. | Something is still missing. |
| 💡 All required fields are filled. Click '🚀 Generate My README' to start the AI analysis. | Everything is ready. |
| ⚠️ Action Required: Please fill in all mandatory context fields (1, 2, 3) and upload your codebase before generating. | The button was clicked while a file or a mandatory field was missing. |
| 🛑 ACTION FAILED: Please enter your Google API Key in the sidebar first! | The key field is empty. |
| ⏳ Processing your codebase and architecting documentation... | The agents are working. |
| ✅ Your README is ready! | The result is shown below. |
| ℹ️ README already generated. Please upload new files or modify context, then click Reset. (pop-up) | A result exists. Click **Reset Application** first. |

### 🛑 Error Messages and What to Do

**Reading files**
| Message | Likely cause | What to do |
| :--- | :--- | :--- |
| ⚠️ Warning: Unsupported file format skipped | The extension is not exactly `.py` or `.ipynb` (the check is case sensitive) | Rename the file with a lowercase extension |
| 🔤 Encoding Error | The file is not saved as UTF-8 | Save the file again as UTF-8 |
| 🧩 Format Error | The notebook is corrupted or is not valid notebook JSON | Open the notebook, check it, and save it again |
| 🔒 Permission Error | The temporary file could not be read | Try again |
| ⚠️ An unexpected error occurred | Any other problem | Read the technical details in the message |

The file messages name the temporary file on the server and not the file name that you uploaded. Generation continues after such an error, and the damaged file contributes no text.

**Generating**
| Message | Likely cause | What to do |
| :--- | :--- | :--- |
| 🔑 Authentication Error | The API key is invalid | Check the key in the sidebar |
| ⏱️ Quota Exceeded | The rate limit of the Gemini API was reached | Wait a moment and try again |
| 🌐 Server Error | The Google AI servers are unavailable | Try again later |
| 🧠 Formatting Error | The output could not be formatted correctly | Click Generate again (after Reset) |
| ⚠️ An unexpected system fault occurred | Any other problem | Read the technical details in the message |

**Showing the result**
| Message | Likely cause | What to do |
| :--- | :--- | :--- |
| ⚠️ Type Mismatch | The result is not text | Reset and generate again |
| 🧩 Encoding Error | The text has invalid characters | Reset and generate again |
| ⚙️ System Fault | The session state is invalid | Refresh the page |
| ⚠️ An unexpected rendering error occurred | Any other problem | Read the technical details in the message |

### 🩺 Common Problems
* **Nothing happens when I click Generate.** If a README is already on the screen, the click only shows a message. Click **Reset Application** first.
* **The app says that a field is missing, but I filled it in.** The three mandatory fields must not be empty, and at least one file must be uploaded.
* **The app asks for the API key although I entered it.** The key must be in the sidebar field. Press Enter after pasting it so that Streamlit stores the value.
* **The README mentions my files incorrectly.** Upload all files that matter, and give more precise context.
* **The Mermaid diagram does not render.** The disclaimer under the diagram says that small syntax fixes can be needed. Fix the quotes or special characters.
* **The generation takes a long time.** Two agents work in sequence, and long code means more text for the model. The page stays blocked until the work is done.
* **An Authentication Error appears, but my key is correct.** The app treats any error message that contains the text "400" as an authentication error, so another problem can show up under this message. Read the technical details in the terminal.

---

## 🔐 Privacy at a Glance

| Item | Sent to the Gemini API? | Where it lives |
| :--- | :--- | :--- |
| The full content of your uploaded files | Yes, as part of the analyzer's task | Temporary files on the server (deleted right after reading), then the text in memory during the run |
| The three context fields, the GitHub URL, and the author name and link | Yes | Session state of the browser tab |
| The generated README | It is written by the model and returned | Session state of the browser tab |
| The API key | Used to call the Gemini API | Session state only. The app does not write it to a file |
| Anonymous usage data | Collected by CrewAI's own telemetry unless you turn it off | See "Environment Variables & API Keys" |

Because the whole code is sent to Google, do not upload code that contains secrets, passwords, or private data. Remove such parts first.

---

## 🧱 Code Walkthrough

### 📄 `app.py`, Section by Section

| Section | Name in the code | What it does |
| :--- | :--- | :--- |
| 0 | Required libraries & dependencies | Imports Streamlit, CrewAI (`Agent`, `Task`, `Crew`, `Process`, `LLM`), and the helpers from `function.py` |
| 1 | Page configuration & session state | Sets the title, icon, wide layout, and sidebar state, draws the header, and calls `init_state()` |
| 2 | Sidebar configuration | Draws the API key field, the file uploader and its status message, the reset button, and the footer |
| 3 | Project context inputs & action controls | Draws the six context inputs and the generate button, and computes `has_required_inputs` |
| 4 | Execution routing & multi-agent AI pipeline | Validates, checks the key, creates the model, reads the files, defines the agents and tasks, runs the crew, and handles errors |
| 5 | Output presentation & download module | Shows the result in two tabs with the download button, and handles rendering errors |

### 🧰 `function.py`, Function by Function

| Function | When it runs | What it does |
| :--- | :--- | :--- |
| `init_state()` | At the start of every run of the page | Creates `result` when it does not exist |
| `reset_result_state()` | **Reset Application** button | Sets `result` to `None` |
| `process_file(uploaded_file)` | For each uploaded file during generation | Writes a temporary file, routes by extension, and always deletes the temporary file |
| `extract_ipynb_content(filename)` | For each `.ipynb` file | Returns the code cells and Markdown cells as labeled text |
| `extract_python_content(filename)` | For each `.py` file | Returns the raw source text |

---

## 💡 Best Practices & FAQ

* **Which files should I upload?**
    The main scripts and notebooks that define how the project works. Upload helper modules too, because the analyzer describes only what it can read.

* **Does the app read the outputs of my notebook cells?**
    No. Only the source of the code cells and the Markdown cells is used. Cell outputs, such as printed text and plots, are not included.

* **Can I upload `requirements.txt`, a Dockerfile, or a `.json` file?**
    No. The uploader accepts only `.py` and `.ipynb` files.

* **Why are the numbers in my README exactly the ones I typed?**
    The prompt tells the agents to use your facts and not to invent numbers. That is why the metrics field matters.

* **Is the README always correct?**
    No. A language model writes it, so it can make mistakes or add claims that are too strong. Review it with the checklist above.

* **Does the app store my code?**
    The app does not save your files. It writes each upload to a temporary file on the server only to read it, and then deletes that file. The text is sent to the Gemini API to produce the README.

* **Does the app remember my earlier runs?**
    No. The app has no conversation memory. Each click on **Generate My README** creates a new crew that sees only the current files and the current context fields. The only thing the app keeps between clicks is the last generated README, so that it stays on the screen. After **Reset Application**, a new run does not use anything from the earlier README.

* **Can I put my own name in the footer of the README?**
    Yes. Fill in "5. Author Name (Optional)" and, if you want a link, "6. Author Profile Link (Optional)". The agents then write the author line with your name. If you leave both empty, the README has no author line.

* **Why do I need my own API key?**
    The app does not hold a key of its own. Each user brings a key, and the quota and the cost belong to that key.

* **Can I use another model?**
    The model name, `gemini/gemini-3.5-flash`, and the temperature, `0.5`, are set in the code. Change them in `app.py` if you want another model.

---

## ⚠️ System Limitations & Future Work

### 🚧 Architectural Limitations

1.  **In-memory processing for the LLM context.**
    *   **Description:** The content of all uploaded files is joined into one string (`all_code`) in memory before it goes to the model.
    *   **Impact:** Very large projects can exceed the context window of the model, which can lead to a cut analysis or a failed run. The memory use of the server also grows with the size of the upload, which matters on platforms with a memory cap, such as Streamlit Community Cloud.
    *   **Trade-off:** A simple pipeline versus scalability for very large codebases.
2.  **Synchronous execution.**
    *   **Description:** `Crew.kickoff()` runs in the same process as the page and blocks it until it finishes.
    *   **Impact:** The page waits behind a spinner, and a slow API makes the app look frozen.
    *   **Trade-off:** Simple control flow versus a responsive interface.
3.  **Temporary files on the server disk.**
    *   **Description:** Each upload is written to a temporary file before it is read, and it is deleted afterward.
    *   **Impact:** This adds a small amount of file input and output, and it needs a writable temporary folder.
    *   **Trade-off:** Easy use of file-based readers such as `nbformat` versus a small dependency on the file system.
4.  **Tight coupling to Streamlit session state.**
    *   **Description:** The result and the key are kept directly in `st.session_state`.
    *   **Impact:** The AI logic is mixed with the page code, so reusing it in another framework needs refactoring.
    *   **Trade-off:** Convenient state handling versus portability.
5.  **Dependence on a single LLM provider.**
    *   **Description:** The analysis and the writing depend entirely on the Gemini API.
    *   **Impact:** An outage, a change of the rate limits, or a change of the price at Google affects the app directly.
    *   **Trade-off:** Strong model capability versus a single point of failure.
6.  **Shallow code analysis.**
    *   **Description:** The analysis is the interpretation of the code text by the model. It does not use AST parsing or a dependency graph.
    *   **Impact:** Subtle architectural details or inter-module dependencies can be missed.
    *   **Trade-off:** Simplicity versus precise, deterministic analysis.
7.  **Hardcoded model and settings.**
    *   **Description:** The model (`gemini/gemini-3.5-flash`) and the temperature (`0.5`) are set in the code.
    *   **Impact:** The user cannot choose another model from the interface.
    *   **Trade-off:** Consistent behavior versus flexibility.
8.  **Unpinned dependencies.**
    *   **Description:** `requirements.txt` lists four packages without versions.
    *   **Impact:** A new release of CrewAI, Streamlit, or `langchain-google-genai` can change the behavior of the app.
    *   **Trade-off:** Always up to date versus reproducible.
9.  **Error handling based on key words.**
    *   **Description:** The app recognizes errors by class names and by text in the message, such as "400", "429", "500", and "503".
    *   **Impact:** A message that happens to contain one of these numbers can be shown under the wrong heading.
    *   **Trade-off:** Short code versus precise error classification.
10. **Errors in one file do not stop the run.**
    *   **Description:** A file that cannot be read shows an error and contributes empty text.
    *   **Impact:** The README can be generated without that file, and the error message names a temporary file and not the uploaded file.
    *   **Trade-off:** One bad file does not block the run versus a possibly incomplete README.

### ⏱️ Runtime Limitations

1.  **API key requirement.** A valid Google Gemini API key is needed at runtime. Without it, the pipeline does not start.
2.  **API rate limits and network latency.** The speed and success of a run depend on the rate limits of the Gemini API and on the network.
3.  **Restricted file types.** Only `.py` and `.ipynb` files are read. Other project files, such as `requirements.txt`, Dockerfiles, `.yaml`, and `.json`, are not processed, and notebook outputs are ignored.
4.  **Token and memory limits.** A very large codebase can reach the token limit of the model and the memory limit of the host.
5.  **No guarantee of the format.** The output follows the rules of the prompt in most cases, but it is not checked by the app. Badges, diagrams, and image paths can need manual fixes.
6.  **Quality depends on the context.** Vague or wrong context leads to a vague or wrong README.

### 🔮 Future Work

* **Asynchronous processing.** Run the pipeline in the background so that the interface stays responsive.
* **More file types.** Read `requirements.txt`, Dockerfiles, `.yaml`, `.json`, and other project files.
* **Notebook outputs.** Include the text outputs of notebook cells as extra context.
* **Advanced code analysis.** Add static analysis, such as AST parsing and linters, for deeper and more deterministic insights.
* **Model selection.** Let the user choose the model and the temperature from the sidebar.
* **Clearer file errors.** Show the name of the uploaded file in the error messages and offer to stop when a file cannot be read.
* **More precise error handling.** Classify errors by their class and status code and not by numbers in the text.
* **Context window management.** Use summarizing, chunking, or retrieval for very large projects.
* **Pinned versions.** Pin the versions in `requirements.txt` for reproducible installs.
* **Persistent storage and feedback.** Save generated READMEs, and let users rate the output to improve the prompts.

---

## ☁️ Deployment Notes
To put the app online (for example on Streamlit Community Cloud):
1. Put `app.py`, `function.py`, and `requirements.txt` in the main folder of a GitHub repository.
2. Create a new app on the platform, choose the repository and the branch, and set `app.py` as the main file.
3. Choose Python 3.11 or newer (up to 3.13) if the platform lets you select the Python version.
4. Deploy. The platform installs the libraries from `requirements.txt`.

Visitors type their own API key into the sidebar, so the server needs no key. Remember that the code that visitors upload is sent to the Gemini API, and that the first start can take a while because CrewAI has many dependencies.

---

## 🔗 Related Projects
The same author built other AI assistants with Streamlit:

| Project | What it does |
| :--- | :--- |
| [InsightSQL Basic](https://github.com/viochris/InsightSQL-Simple) | Ask a SQLite database questions in plain language with a LangChain SQL agent. |
| [InsightSQL ReAct Engine](https://github.com/viochris/InsightSQL-ReAct-Engine) | The upgraded version with a custom ReAct prompt, summary memory, and a language selector. |
| [InsightData](https://github.com/viochris/insight-data-ai-analyst) | Analyze CSV, Excel, and Google Sheets data with a Pandas agent that also draws charts. |

---

## 📚 Glossary
* **Agent:** A language model with a role, a goal, and a way of working.
* **Crew:** A group of agents in CrewAI that works through a list of tasks.
* **Task:** A job that is given to an agent, with a description and an expected output.
* **Sequential process:** The tasks run one after the other, and each task receives the result of the earlier one.
* **LLM (large language model):** The model that reads and writes text. Here it is Google Gemini.
* **Prompt:** The instructions and text that are given to the model.
* **Context window:** The maximum amount of text that a model can read at once.
* **Session state:** The temporary memory that Streamlit keeps for one open browser tab.
* **Mermaid:** A text format that GitHub turns into a diagram.
* **Telemetry:** Anonymous usage data that a library can send to its makers.

---
**Author:** [Silvio Christian, Joe](https://github.com/viochris)

*"Documenting code is an act of empathy; automating it is an act of engineering brilliance."*
