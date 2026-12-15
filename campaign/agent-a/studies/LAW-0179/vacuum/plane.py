# Use the sibling audit to extend the array to L=128.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'heat'))
from boundary import run
run(128)
