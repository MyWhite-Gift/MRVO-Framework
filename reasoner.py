"""Reasoner module for MRVO Framework."""

import logging
import owlready2

logger = logging.getLogger(__name__)

class MRVOReasoner:
    """Reasoner wrapper for MRVO framework."""
    
    def __init__(self, ontology_manager, reasoner_type="pellet"):
        self.om = ontology_manager
        self.reasoner_type = reasoner_type
    
    def classify(self):
        """Perform classification."""
        if not self.om.owlready_onto:
            logger.error("No ontology loaded")
            return False
        
        try:
            with self.om.owlready_onto:
                owlready2.sync_reasoner(
                    reasoner=self.reasoner_type,
                    infer_property_values=True
                )
            return True
        except Exception as e:
            logger.error(f"Classification failed: {e}")
            return False
    
    def detect_value_tensions(self):
        """Detect value tensions using inference."""
        tensions = []
        
        if not self.om.owlready_onto:
            return tensions
        
        # Check for projects with NationalFirstRisk
        if hasattr(self.om.owlready_onto, "Project"):
            for project in self.om.owlready_onto.Project.instances():
                has_risk = False
                
                # Check components for Non-Allied origin
                if hasattr(project, "usesComponent"):
                    for component in project.usesComponent:
                        if hasattr(component, "hasOrigin") and "Non-Allied" in str(component.hasOrigin[0]):
                            has_risk = True
                            break
                
                # Check if project exhibits Agility and Innovation
                has_agility = False
                has_innovation = False
                
                if hasattr(project, "exhibitsValue"):
                    for value in project.exhibitsValue:
                        if "Agility" in str(value):
                            has_agility = True
                        if "Innovation" in str(value):
                            has_innovation = True
                
                if has_risk and has_agility and has_innovation:
                    tensions.append({
                        "project": str(project.iri),
                        "type": "Agility ∩ Innovation ∩ NationalFirstRisk"
                    })
        
        return tensions