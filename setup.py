"""Packaging for the car-price regression scaffold."""
from pathlib import Path
import setuptools

long_description = Path(__file__).with_name("README.md").read_text(encoding="utf-8")

setuptools.setup(
    name="cnnRegression",
    version="0.0.0",
    author="Ape12b",
    description="Car-price regression project scaffold (no trained model)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Ape12b/car_price_prediction",
    project_urls={"Bug Tracker": "https://github.com/Ape12b/car_price_prediction/issues"},
    package_dir={"": "src"},
    packages=setuptools.find_packages(where="src"),
)
