from setuptools import setup, find_packages

setup(
    name="nina-client",
    version="0.1.0",
    description="Python client library for NINA Advanced API",
    author="Your Name",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "httpx>=0.27.0",
        "pydantic>=2.0.0",
    ],
)
