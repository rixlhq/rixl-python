"""Installs the generated tree in sdk/ as the rixl_sdk package.

Kiota generates the client for that namespace and wipes sdk/ on every run, so the
package name is set here and not by a folder or an __init__.py inside sdk/.
"""

from setuptools import find_namespace_packages, setup

PACKAGE = "rixl_sdk"

setup(
    package_dir={PACKAGE: "sdk"},
    packages=[PACKAGE] + [f"{PACKAGE}.{name}" for name in find_namespace_packages("sdk", exclude=["*.egg-info"])],
)
