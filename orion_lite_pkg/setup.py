from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'orion_lite_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share',package_name, 'URDF','mesh_description','urdf'), glob('URDF/mesh_description/urdf/*.urdf')),
        (os.path.join('share',package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share',package_name, 'URDF','mesh_description','meshes'), glob('URDF/mesh_description/meshes/*.stl')),
        (os.path.join('share', package_name, 'rviz2'), glob('rviz2/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='danirob',
    maintainer_email='daniel6968.felipe@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
