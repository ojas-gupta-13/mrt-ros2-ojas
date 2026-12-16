from setuptools import find_packages, setup

package_name = 'rover_brain'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ojas-gupta',
    maintainer_email='ojas.gu10@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'health_node = rover_brain.health_node:main',
        'mode_server = rover_brain.mode_server:main',
        'counter_pub = rover_brain.counter_pub:main',
        'counter_sub = rover_brain.counter_sub:main'
        ],
    },
)
