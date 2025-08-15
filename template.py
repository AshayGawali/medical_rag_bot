import os
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s')

project_name = "MEDICAL_RAG_BOT"

# List of files and directories to create
list_of_files = [
    "src/__init__.py",
    "src/components/__init__.py",
    "src/components/load_and_split_pdf.py",
    "src/components/load_embedding_model.py",
    "src/components/load_llm_model.py",
    "src/components/load_retriever.py",
    "src/components/load_vectorstore.py",
    "src/pipelines/__init__.py",
    "src/pipelines/data_pipeline.py",
    "src/pipelines/rag_pipeline.py",
    "src/config/__init__.py",
    "src/config/config.yaml",
    "src/config/config_loader.py",
    "src/prompts/__init__.py",
    "src/prompts/prompt_template.py",
    "src/utils/__init__.py",
    "src/utils/logger.py",
    "src/utils/exceptions.py",
    "src/main.py",
    "data/.gitkeep",
    "cache/.gitkeep",
    "logs/.gitkeep",
    "vectorstore/.gitkeep",
    ".env",
    "pyproject.toml",
    "requirements.txt",
    "README.md",
    ".gitignore"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    # Create directories if they do not exist
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Ensured directory exists: {filedir}")

    # Create empty files if they do not exist
    if not filepath.exists() or filepath.stat().st_size == 0:
        with open(filepath, "w") as f:
            pass
        logging.info(f"Created empty file: {filepath}")
    else:
        logging.info(f"File already exists: {filepath}")
