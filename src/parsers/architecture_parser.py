"""Parser for application architecture (YAML/JSON)."""
import json
import yaml
from pathlib import Path
from typing import Union
from ..models.architecture import Architecture


class ArchitectureParser:
    """Parses architecture definitions from YAML or JSON."""
    
    @staticmethod
    def parse(file_path: Union[str, Path]) -> Architecture:
        """Parse architecture from YAML or JSON file."""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Architecture file not found: {file_path}")
        
        with open(path, 'r') as f:
            if path.suffix.lower() in ['.yaml', '.yml']:
                data = yaml.safe_load(f)
            elif path.suffix.lower() == '.json':
                data = json.load(f)
            else:
                raise ValueError(f"Unsupported file format: {path.suffix}")
        
        return Architecture(**data)
    
    @staticmethod
    def parse_from_dict(data: dict) -> Architecture:
        """Parse architecture from dictionary."""
        return Architecture(**data)

