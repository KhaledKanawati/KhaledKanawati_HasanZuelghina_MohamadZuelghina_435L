from pathlib import Path
import sys
from pybuilder.core import init, task
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from build_support import action

name = 'vulnerabilities'
version = '2.0.0'
authors = ['Khaled Kanawati']
summary = 'Sprint II vulnerabilities service'
default_task = 'build'

@init
def configure(project):
    project.depends_on('Flask', '>=3.1,<4')
    project.depends_on('waitress', '>=3,<4')
    project.build_depends_on('pytest', '>=8,<10')

@task
def build():
    action(name, 'build')

@task
def test():
    action(name, 'test')

@task
def package():
    action(name, 'package')

@task
def clean():
    action(name, 'clean')

@task
def install():
    action(name, 'install')
