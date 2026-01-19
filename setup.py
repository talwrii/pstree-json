import setuptools

setuptools.setup(
    name='pstree-json',
    version="1.0.0",
    author='Author',
    long_description_content_type='text/markdown',
    author_email='talwrii@gmail.com',
    description='Output the process tree in machine-readable JSON.',
    license='MIT',
    keywords='pstree,process,process,tree,sysadmin,JSON',
    url='',
    install_requires=["psutil"],
    packages=["pstree_json"],
    long_description=open('README.md').read(),
    entry_points={
        'console_scripts': ['pstree-json=pstree_json.main:main']
    }
)
