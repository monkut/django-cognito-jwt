from setuptools import find_packages, setup

install_requires = [
    "Django>=5.2.16,<5.3",
    "cryptography>=49.0.0",
    "djangorestframework>=3.17.1",
    "pyjwt>=2.13.0",
    "requests>=2.34.2",
]

docs_require = [
    "sphinx>=9.1.0",
]

tests_require = [
    "coverage[toml]>=7.15.2",
    "pytest>=9.1.1",
    "pytest-django>=4.12.0",
    "pytest-cov>=7.1.0",
    "pytest-responses>=0.6.0",
    # Linting
    "isort>=8.0.1",
    "flake8>=7.3.0",
    "flake8-blind-except>=0.2.1",
    "flake8-debugger>=4.1.2",
]

setup(
    name="django-cognito-jwt",
    version="0.0.4",
    description="Django backends for AWS Cognito JWT",
    long_description=open("README.rst", "r").read(),
    url="https://github.com/LabD/django-cognito-jwt",
    author="Michael van Tellingen",
    author_email="m.vantellingen@labdigital.nl",
    install_requires=install_requires,
    extras_require={"docs": docs_require, "test": tests_require,},
    python_requires=">=3.10",
    use_scm_version=True,
    entry_points={},
    package_dir={"": "src"},
    packages=find_packages("src"),
    include_package_data=True,
    license="MIT",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Web Environment",
        "Framework :: Django",
        "Framework :: Django :: 5.2",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
    zip_safe=False,
)
