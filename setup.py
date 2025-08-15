from setuptools import setup, find_packages
from pathlib import Path

# Read requirements from requirements.txt
def get_requirements():
    requirements_path = Path(__file__).parent / "requirements.txt"
    with open(requirements_path, encoding='utf-8') as f:
        return [line.strip() for line in f 
                if line.strip() and not line.startswith('#')]

setup(
    name="medical_rag_bot",  # Using underscores is Python convention
    version="0.1.0",  # Consistent version format
    author="Ashay Gawali",
    author_email="gawali.ashay@gmail.com",
    description="A Retrieval-Augmented Generation (RAG) chatbot for medical documents.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    
    # Proper package discovery for src/ structure:
    packages=find_packages(),
    
    install_requires=get_requirements(),
    python_requires=">=3.12",  # Matches your requirements

    # Additional metadata
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    include_package_data=True,  # For non-Python files
    zip_safe=False,
    )