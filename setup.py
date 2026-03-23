from setuptools import setup, find_packages

package_name = 'my_robot_pkg'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(),
    install_requires=['setuptools'],
    entry_points={
        'console_scripts': [
            'sensor_pub = my_robot_pkg.sensor_publisher:main',
            'sensor_sub = my_robot_pkg.sensor_subscriber:main',
            'dist_server = my_robot_pkg.distance_server:main',
            'dist_client = my_robot_pkg.distance_client:main',
            'nav_server = my_robot_pkg.navigate_server:main',
            'nav_client = my_robot_pkg.navigate_client:main',
        ],
    },
)