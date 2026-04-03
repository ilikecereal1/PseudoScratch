"""Simple sb3 Project Extractor"""
import zipfile
import json
from pathlib import Path
from typing import Union, Dict, Any
import tempfile
import os
import shutil

class Sb3ProjectExtractor:
    """Extracts files from an sb3 project."""

    def __init__(self, zip_path: Union[str, Path]):
        """
        Initialize the extractor with a zip file path.

        Args:
            zip_path: Path to the zip file to extract from.

        Raises:
            FileNotFoundError: If the zip file does not exist.
            zipfile.BadZipFile: If the file is not a valid zip archive.
        """
        self.zip_path = Path(zip_path)
        if not self.zip_path.exists():
            raise FileNotFoundError(f"Zip file not found: {self.zip_path}")
        if not zipfile.is_zipfile(self.zip_path):
            raise zipfile.BadZipFile(f"Not a valid zip file: {self.zip_path}")

        self.temp_dir: str | None = None
        self.extracted_files: Dict[str, Any] = {}

    def extract(self, extract_path: Union[str, Path, None] = None) -> Path:
        """
        Extract all files from the zip archive.

        Args:
            extract_path: Directory to extract to. If None, creates a temporary directory.

        Returns:
            Path to the extraction directory.

        Raises:
            zipfile.BadZipFile: If extraction fails.
        """
        if extract_path is None:
            self.temp_dir = tempfile.mkdtemp()
            extract_path_obj = Path(self.temp_dir)
        else:
            extract_path_obj = Path(extract_path)
            extract_path_obj.mkdir(parents=True, exist_ok=True)

        with zipfile.ZipFile(self.zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path_obj)

        return extract_path_obj

    def get_project_json(self, extract_path: Union[str, Path, None] = None) -> Dict[str, Any]:
        """
        Extract the sb3 project and retrieve the project.json file content.

        Args:
            extract_path: Directory to extract to. If None, creates a temporary directory.

        Returns:
            Dictionary containing the parsed JSON from project.json.

        Raises:
            FileNotFoundError: If project.json is not found in the archive.
            json.JSONDecodeError: If project.json is not valid JSON.
        """
        extracted_dir = self.extract(extract_path)

        # Search for project.json in the extracted files
        project_json_path = extracted_dir / "project.json"

        if not project_json_path.exists():
            # Try searching recursively
            for root, _, files in os.walk(extracted_dir):
                if "project.json" in files:
                    project_json_path = Path(root) / "project.json"
                    break
            else:
                raise FileNotFoundError(
                    f"project.json not found in archive: {self.zip_path}"
                )

        with open(project_json_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def cleanup(self):
        """Clean up temporary directory if one was created."""
        if self.temp_dir and os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
            self.temp_dir = None

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - cleans up temporary files."""
        self.cleanup()
