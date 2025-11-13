"""Parser for NFR definitions (YAML/JSON)."""
import json
import yaml
from pathlib import Path
from typing import Union
from ..models.nfr import NFR


class NFRParser:
    """Parses NFR definitions from YAML or JSON."""
    
    @staticmethod
    def parse(file_path: Union[str, Path]) -> NFR:
        """Parse NFR from YAML or JSON file."""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"NFR file not found: {file_path}")
        
        with open(path, 'r') as f:
            if path.suffix.lower() in ['.yaml', '.yml']:
                data = yaml.safe_load(f)
            elif path.suffix.lower() == '.json':
                data = json.load(f)
            else:
                raise ValueError(f"Unsupported file format: {path.suffix}")
        
        return NFR(**data)
    
    @staticmethod
    def parse_from_dict(data: dict) -> NFR:
        """Parse NFR from dictionary."""
        return NFR(**data)

