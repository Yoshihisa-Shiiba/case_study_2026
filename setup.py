from setuptools import find_packages, setup

package_name = 'move1m'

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
    maintainer='shiiba',
    maintainer_email='yoshihisa.shiiba@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'move_forward = move1m.move_forward:main',
            'subscriber_odom = move1m.subscriber_odom:main',
            'move_1m = move1m.move_1m:main',
        ]
        
    },
)
