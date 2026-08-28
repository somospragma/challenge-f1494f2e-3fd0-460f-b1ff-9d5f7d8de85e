from setuptools import setup, find_packages

setup(
    name='mobile_tests',
    version='1.0',
    packages=find_packages(),
    install_requires=[
        'Appium-Python-Client==2.2.0',
        'pytest==7.1.2',
        'allure-pytest==2.8.10'
    ]
)