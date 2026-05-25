import re
import setuptools

with open("naipy/__init__.py", encoding="utf-8") as f:
    version = re.search(r'^__version__\s*=\s*[\'"]([^\'"]+)[\'"]', f.read(), re.M).group(1)

with open("README.md", "r", encoding="UTF-8") as fh:
    long_description = fh.read()

setuptools.setup(
    name="naipy",
    version=version,
    author="devksy",
    author_email="d3vksy@gmail.com",
    description="A simple and efficient Python wrapper for Naver API (Search, Papago Translation)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/d3vksy/Naipy",
    packages=setuptools.find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "requests>=2.28.0",
        "aiohttp>=3.8.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.20.0",
            "black>=23.0.0",
            "ruff>=0.1.0",
            "mypy>=1.0.0",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: Korean",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords="naver api search papago translation",
    project_urls={
        "Bug Reports": "https://github.com/d3vksy/Naipy/issues",
        "Source": "https://github.com/d3vksy/Naipy",
        "Documentation": "https://naipy.notion.site/",
    },
)
