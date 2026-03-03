"""Ontology Manager for MRVO Framework."""

import logging
from pathlib import Path
import owlready2
from rdflib import Graph

logger = logging.getLogger(__name__)

class OntologyManager:
    """Manages OWL ontology operations."""
    
    def __init__(self, ontology_path=None):
        self.owlready_onto = None
        self.rdflib_graph = Graph()
        self.base_iri = "http://example.org/mrvo#"
        
        if ontology_path:
            self.load_ontology(ontology_path)
    
    def load_ontology(self, path):
        """Load ontology from file."""
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        
        logger.info(f"Loading ontology from {path}")
        self.owlready_onto = owlready2.get_ontology(str(path)).load()
        self.rdflib_graph.parse(str(path))
        
        return self
    
    def get_classes(self):
        """Get all class names."""
        if self.owlready_onto:
            return [cls.iri for cls in self.owlready_onto.classes()]
        return []
    
    def get_individuals(self, class_type=None):
        """Get individuals, optionally filtered by class."""
        if not self.owlready_onto:
            return []
        
        if class_type:
            cls = self.owlready_onto.search_one(iri=class_type)
            if cls:
                return [ind.iri for ind in cls.instances()]
        return [ind.iri for ind in self.owlready_onto.individuals()]