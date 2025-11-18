from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pip-progress-bars",
    version="1.0.0",
    author="Muzammil Haider",
    author_email="muzamilhaider444@example.com",
    description="Beautiful animated progress bars for pip installations by Muzammil Haider",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Haideransari444/pip-progress-bars",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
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
        "pip>=20.0",
    ],
    entry_points={
        "console_scripts": [
            "ppip=pip_progress_bars.cli:main",
            "pip-fancy=pip_progress_bars.cli:main",
        ],
    },
    keywords="pip progress bar animation terminal cli",
    project_urls={
        "Bug Reports": "https://github.com/Haideransari444/pip-progress-bars/issues",
        "Source": "https://github.com/Haideransari444/pip-progress-bars",
    },
)