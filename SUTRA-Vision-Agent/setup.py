#!/usr/bin/env python3
"""
SUTRA Vision Agent - Setup Script
Project setup configuration
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = ""
if readme_file.exists():
    long_description = readme_file.read_text(encoding="utf-8")

setup(
    name="sutra-vision-agent",
    version="1.0.0",
    author="SUTRA Vision Team",
    author_email="team@sutra-vision.dev",
    description="Smart Download & Setup System for Development Tools",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/SUTRA-Vision-Agent",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/SUTRA-Vision-Agent/issues",
        "Documentation": "https://github.com/yourusername/SUTRA-Vision-Agent/docs",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Web Environment",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: System :: Software Distribution",
        "Topic :: System :: Installation/Setup",
    ],
    python_requires=">=3.10",
    install_requires=[
        "fastapi>=0.104.0",
        "uvicorn>=0.24.0",
        "requests>=2.31.0",
        "aiohttp>=3.9.0",
        "pydantic>=2.5.0",
        "pyyaml>=6.0",
        "tqdm>=4.66.0",
        "psutil>=5.9.0",
        "packaging>=23.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "black>=23.10.0",
            "flake8>=6.1.0",
            "mypy>=1.6.0",
        ],
        "docs": [
            "sphinx>=7.2.0",
            "sphinx-rtd-theme>=1.3.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "sutra-vision=src.agents.vision_agent:main",
            "sutra-api=src.api.routes:main",
        ],
    },
    include_package_data=True,
    keywords="setup installer download development tools python node git docker",
    zip_safe=False,
)
