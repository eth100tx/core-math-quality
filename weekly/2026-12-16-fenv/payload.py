"""Diagnose the first powf mismatch without recompiling either library object."""
from pathlib import Path
import sys
s=Path(__file__).with_name("check.c").read_text()
s=s.replace("&& bits[i]+flags[i]+errors[i]==0", "&& i==1")
Path(sys.argv[1]).write_text(s)
