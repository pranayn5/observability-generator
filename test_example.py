#!/usr/bin/env python3
"""Quick test script to verify the observability generator works."""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.parsers.architecture_parser import ArchitectureParser
from src.parsers.nfr_parser import NFRParser
from src.generators.slo_generator import SLOGenerator
from src.generators.alert_generator import AlertGenerator

def test_basic_functionality():
    """Test basic parsing and generation."""
    print("Testing observability generator...")
    
    try:
        # Parse architecture
        arch = ArchitectureParser.parse("examples/architecture.yaml")
        print(f"✅ Architecture parsed: {len(arch.services)} services")
        
        # Parse NFRs
        nfr = NFRParser.parse("examples/nfr.yaml")
        print(f"✅ NFRs parsed: {len(nfr.objectives)} objectives")
        
        # Generate SLOs/SLIs
        slo_gen = SLOGenerator(arch, nfr)
        slis = slo_gen.generate_slis()
        slos = slo_gen.generate_slos()
        print(f"✅ Generated {len(slis)} SLIs and {len(slos)} SLOs")
        
        # Generate alerts
        alert_gen = AlertGenerator(arch, nfr, slos)
        alerts = alert_gen.generate_alerts()
        print(f"✅ Generated {len(alerts)} alert rules")
        
        print("\n✨ All tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_basic_functionality()
    sys.exit(0 if success else 1)

