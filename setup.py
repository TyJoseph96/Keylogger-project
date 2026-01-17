from setuptools import setup, find_packages

setup(
    name='keylogger-project',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='An educational keylogger project for monitoring and logging keystrokes with encryption.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/keylogger-project',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'pynput',
        'cryptography',
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.7',
)