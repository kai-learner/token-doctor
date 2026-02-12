from setuptools import setup, find_packages

setup(
    name='token-doctor',
    version='0.1.0',
    description='A comprehensive token validation and security analysis utility',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='OpenClaw Development Team',
    author_email='support@openclaw.dev',
    url='https://github.com/openclaw-dev/token-doctor',
    packages=find_packages(),
    install_requires=[
        'cryptography>=3.4.7',
        'pyjwt>=2.1.0',
        'requests>=2.25.1',
    ],
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
    keywords='token security validation jwt oauth',
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'token-doctor=token_doctor.cli:main',
        ],
    },
)