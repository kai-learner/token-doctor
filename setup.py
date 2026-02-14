# This is a compatibility script for systems without pyproject.toml support
from setuptools import setup, find_packages

setup(
    name="token-doctor",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click",
        "cryptography",
        "pytz",
        "tabulate"
    ],
    entry_points={
        "console_scripts": [
            "token-doctor=token_doctor.cli:main"
        ]
    },
    extras_require={
        "test": ["pytest"]
    }
)