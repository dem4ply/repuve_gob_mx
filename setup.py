#!/usr/bin/env python
# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

with open('README.rst') as readme_file:
    readme = readme_file.read()

with open('HISTORY.rst') as history_file:
    history = history_file.read()

requirements = [ 'chibi-browser>=1.0.0' ]

setup(
    author="dem4ply",
    author_email='dem4ply@gmail.com',
    classifiers=[
        'Development Status :: 2 - Pre-Alpha',
        'Intended Audience :: Developers',
        'License :: Public Domain',
        'Natural Language :: English',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
    ],
    description="Herramienta para extraer datos de www2.repuve.gob.mx",
    entry_points={
        'console_scripts': [
            'repuve_gob_mx=repuve_gob_mx.cli:main',
        ],
    },
    install_requires=requirements,
    license="WTFPL",
    long_description=readme + '\n\n' + history,
    include_package_data=True,
    keywords='repuve_gob_mx',
    name='repuve_gob_mx',
    packages=find_packages(include=['repuve_gob_mx', 'repuve_gob_mx.*']),
    url='https://github.com/dem4ply/repuve_gob_mx',
    version='0.0.1',
    zip_safe=False,
)
