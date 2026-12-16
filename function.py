# ==============================================================================
# 0. REQUIRED LIBRARIES & DEPENDENCIES
# ==============================================================================
# Standard library utilities for file paths and temporary file handling
import os
import tempfile

# Third-party libraries for Jupyter Notebook parsing and web framework state
import nbformat
import streamlit as st


# ==============================================================================
# 1. SESSION STATE MANAGEMENT
# ==============================================================================
def init_state():
    """
    Initializes required session state variables on initial load.
    'result' stores the final generated README content so it survives app reruns (like clicking Download).
    """
    if "result" not in st.session_state:
        st.session_state.result = None


def reset_result_state():
    """
    Callback triggered by the 'Reset Application' button in the sidebar.
    Clears the previous AI generation result from the screen to reset the application state.
    """
    st.session_state.result = None


# ==============================================================================
# 2. FILE PROCESSING & ROUTING
# ==============================================================================
def process_file(uploaded_file):
    """
    Processes an uploaded file by saving it to a temporary path, extracting its
    content based on the file extension, and ensuring proper cleanup of the temp file.

    Args:
        uploaded_file: The Streamlit UploadedFile object.

    Returns:
        str: The extracted text content from the file, or an empty string if unsupported/failed.
    """
    filename = uploaded_file.name
    file_ext = os.path.splitext(filename)[-1]

    # Create a temporary file to store the uploaded bytes.
    # delete=False ensures the file persists long enough for extraction functions to read it.
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_file_path = tmp_file.name

    file_content = ""

    try:
        # Route the extraction mechanism based on strict file extension validation
        if filename.endswith(".py") and file_ext == ".py":
            file_content = extract_python_content(filename, tmp_file_path)

        elif filename.endswith(".ipynb") and file_ext == ".ipynb":
            file_content = extract_ipynb_content(filename, tmp_file_path)

        else:
            # Prevent AI confusion by strictly rejecting unsupported formats
            st.warning(f"⚠️ Warning: Unsupported file format skipped -> {filename}")

        return file_content

    except Exception as e:
        # Hybrid checking: Extract both the exact error class name and the text message
        error_type = type(e).__name__
        error_msg = str(e)

        if error_type == "UnicodeDecodeError" or "codec can't decode" in error_msg:
            st.error(f"🔤 Encoding Error: Cannot read '{filename}'. Please ensure it is a standard UTF-8 text file.")

        elif error_type == "NotJSONError" or "json" in error_msg.lower() or "Expecting value" in error_msg:
            st.error(f"🧩 Format Error: The Jupyter Notebook '{filename}' is corrupted or not a valid JSON structure.")

        elif error_type == "PermissionError" or "Permission denied" in error_msg:
            st.error(f"🔒 Permission Error: Access denied when attempting to read the temporary file for '{filename}'.")

        else:
            # Fallback capturing the exact error class and message
            st.error(f"⚠️ An unexpected system error occurred while processing '{filename}' [{error_type}]:\n\n{error_msg}")

        return ""

    finally:
        # Critical cleanup step: Always remove the temporary file to prevent memory/storage leaks
        if os.path.exists(tmp_file_path):
            os.remove(tmp_file_path)


# ==============================================================================
# 3. CONTENT EXTRACTION UTILITIES
# ==============================================================================
def extract_ipynb_content(filename, file_path=None):
    """
    Parses a Jupyter Notebook (.ipynb) file and extracts its contents.
    Separates executable code blocks from markdown documentation to provide
    the AI with both the technical logic and the developer's thought process.

    Args:
        filename (str): Original display name (or path) of the Jupyter Notebook.
        file_path (str, optional): Actual file path to read from (e.g., temporary file path).
            Defaults to None, in which case `filename` is used as the path.

    Returns:
        str: A formatted string containing all code and text cells,
             or an empty string if an error occurs.
    """
    try:
        # Enforce UTF-8 encoding to prevent parsing errors across different OS environments
        with open(file_path or filename, "r", encoding="utf-8") as file:
            nb = nbformat.read(file, as_version=4)

        content = []

        # Iterate through the notebook structure and tag cells accordingly for the LLM prompt
        for cell in nb.cells:
            if cell.cell_type == "code":
                content.append(f"### [CODE CELL]\n{cell.source}")
            elif cell.cell_type == "markdown":
                content.append(f"### [TEXT CELL / MARKDOWN]\n{cell.source}")

        # Join all extracted cells with double line breaks to maintain structural readability
        return "\n\n".join(content)

    except Exception as e:
        error_type = type(e).__name__
        error_msg = str(e)

        # Hybrid checking for Jupyter Notebook parsing failures
        if error_type == "FileNotFoundError" or "No such file" in error_msg:
            st.error(f"📂 File Error: Cannot locate the notebook at '{filename}'.")

        elif error_type == "NotJSONError" or "json" in error_msg.lower() or "Expecting value" in error_msg:
            st.error(f"🧩 Format Error: '{filename}' is corrupted or not a valid Jupyter Notebook JSON structure.")

        elif error_type == "UnicodeDecodeError" or "codec can't decode" in error_msg:
            st.error(f"🔤 Encoding Error: Failed to read '{filename}'. Ensure it is UTF-8 encoded.")

        else:
            # Fallback capturing the exact error class and message
            st.error(f"⚠️ An unexpected error occurred while parsing the notebook '{filename}' [{error_type}]:\n\n{error_msg}")

        return ""


def extract_python_content(filename, file_path=None):
    """
    Reads and extracts the raw text content from a standard Python (.py) file.
    Provides the baseline source code required for the AI's technical analysis.

    Args:
        filename (str): Original display name (or path) of the Python script.
        file_path (str, optional): Actual file path to read from (e.g., temporary file path).
            Defaults to None, in which case `filename` is used as the path.

    Returns:
        str: The raw source code of the file, or an empty string if an error occurs.
    """
    try:
        # Open file in read mode with strict UTF-8 encoding for safe text extraction
        with open(file_path or filename, "r", encoding="utf-8") as file:
            file_content = file.read()

        return file_content

    except Exception as e:
        error_type = type(e).__name__
        error_msg = str(e)

        # Hybrid checking for standard text file reading failures
        if error_type == "FileNotFoundError" or "No such file" in error_msg:
            st.error(f"📂 File Error: Cannot locate the Python script at '{filename}'.")

        elif error_type == "UnicodeDecodeError" or "codec can't decode" in error_msg:
            st.error(f"🔤 Encoding Error: Failed to read '{filename}'. Ensure it is a standard UTF-8 text file.")

        elif error_type == "PermissionError" or "Permission denied" in error_msg:
            st.error(f"🔒 Permission Error: Access denied when attempting to read '{filename}'.")

        else:
            # Fallback capturing the exact error class and message
            st.error(f"⚠️ An unexpected error occurred while reading the Python script '{filename}' [{error_type}]:\n\n{error_msg}")

        return ""
