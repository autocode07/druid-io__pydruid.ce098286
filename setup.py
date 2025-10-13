import sys
from setuptools import setup
from setuptools.command.test import test as TestCommand


class PyTest(TestCommand):
    user_options = [('pytest-args=', 'a', 'Arguments to pass to py.test')]

    def initialize_options(self):
        """TODO: Implement this function"""
        TestCommand.initialize_options(self)
        self.pytest_args = None

    def finalize_options(self):
        """TODO: Implement this function"""
        TestCommand.finalize_options(self)
        if self.pytest_args is None:
            self.pytest_args = []

    def run_tests(self):
        """TODO: Implement this function"""
        import pytest
        errno = pytest.main(self.pytest_args)
        sys.exit(errno)


install_requires = [
    "six >= 1.9.0",
]

extras_require = {
    "pandas": ["pandas"],
    "async": ["tornado"]
}

# only require simplejson on python < 2.6
if sys.version_info < (2, 6):
    install_requires.append("simplejson >= 3.3.0")

setup(
    name='pydruid',
    version='0.3.0',
    author='Deep Ganguli',
    author_email='deep@metamarkets.com',
    packages=['pydruid', 'pydruid.utils'],
    url='http://pypi.python.org/pypi/pydruid/',
    license='Apache License, Version 2.0',
    description='A Python connector for Druid.',
    long_description='See https://github.com/druid-io/pydruid for more information.',
    install_requires=install_requires,
    extras_require=extras_require,
    tests_require=['pytest', 'six', 'mock'],
    cmdclass={'test': PyTest},
)
