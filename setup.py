#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name="mrvo-framework",
    version="1.0.0",
    author="Shichanok Klomjit",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "rdflib>=6.0.0",
        "owlready2>=0.40",
    ],
    entry_points={
        "console_scripts": [
            "mrvo=mrvo.cli.commands:cli",
        ],
    },
)