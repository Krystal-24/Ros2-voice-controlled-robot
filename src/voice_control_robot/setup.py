from setuptools import find_packages, setup

package_name = 'voice_control_robot'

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
    maintainer='cytal',
    maintainer_email='krystal.rbb2226@saintgits.org',
    description='ROS 2 voice controlled robot',
    license='Apache License 2.0',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'voice_node = voice_control_robot.voice_node:main',
        ],
    },
)

