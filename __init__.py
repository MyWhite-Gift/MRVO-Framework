"""MRVO Framework - Military Research Value Ontology."""

__version__ = "1.0.0"

from .ontology_manager import OntologyManager
from .reasoner import MRVOReasoner
from .validator import SHACLValidator
from .query_engine import QueryEngine
from .data_loader import DataLoader

__all__ = [
    "OntologyManager",
    "MRVOReasoner", 
    "SHACLValidator",
    "QueryEngine",
    "DataLoader",
]