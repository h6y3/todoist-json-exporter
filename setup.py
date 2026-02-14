from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="todoist-json-exporter",
    version="1.0.0",
    author="Todoist JSON Exporter Contributors",
    description="Export Todoist tasks with comprehensive metadata in JSON format for LLM analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/todoist-json-exporter",
    py_modules=["todoist_exporter"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "todoist-api-python>=2.1.0",
    ],
    entry_points={
        "console_scripts": [
            "todoist-export=todoist_exporter:main",
        ],
    },
)
