from .projectscanner import projectScanner
from .projectanalyser import projectAnalyser
import sys
import json

def main() -> None:
   scannedFiles = projectScanner(sys.argv)
   print(json.dumps(projectAnalyser(scannedFiles),indent=2))
