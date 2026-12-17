from setuptools import find_packages, setup

package_name = 'turtle_controller'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Busra Seles',
    maintainer_email='268747942+busraseles@users.noreply.github.com',
    description='A ROS 2 Python publisher package for controlling Turtlesim using Twist velocity messages.',
    license='All Rights Reserved',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'turtle_forward = turtle_controller.turtle_forward:main',
        ],
    },
)
