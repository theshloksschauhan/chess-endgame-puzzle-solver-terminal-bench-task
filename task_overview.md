# Task Overview

This is a minimal-material forced-mate chess puzzle executed entirely inside
a deterministic CLI sandbox.

The agent must:

• Read a FEN position  
• Identify the forced mate  
• Output legal SAN moves  
• Trigger python-chess to verify checkmate  

The task tests:

• Symbolic reasoning  
• State-space search  
• Chess legality  
• Exact string formatting  
• Multi-step planning  

This task intentionally punishes approximate reasoning.
