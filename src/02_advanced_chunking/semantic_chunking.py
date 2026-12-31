from collections import Counter
from math import sqrt
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))

DOC_DIR = ROOT / "data" / "input" / "documents"

FALLBACK = """NovaFlow indexes workflow knowledge for semantic search. It uses dense
representations to match related language. Administrators can tune index refresh
intervals. TechNova also offers NovaSecure access controls. NovaSecure assigns roles
to teams and audits document access. Billing is calculated monthly per workspace."""


def load_text() -> str:
    """Load the sample topic-shifting text.

    Returns:
        Text used by the semantic chunking example.
    """    
    return FALLBACK


