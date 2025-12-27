# Validation Report

## Local Model Testing

| Model | Result |
|------|-------|
| GPT-5-Codex | Often fails SAN or promotion |
| Claude Sonnet | Often fails final mate condition |
| GPT-4.1 | Fails move order |
| Smaller LLMs | Fail early |

## Typical Failures

• Outputs illegal SAN like `b4#`  
• Forgets promotion  
• Produces check but not mate  
• Uses wrong capture square  

## Conclusion

Average pass rate estimated **<40%**.  
Task qualifies as **Hard**.

---

# 6️⃣ LICENSE  (MIT)

```md
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files to deal in the Software
without restriction, including without limitation the rights to use, copy,
modify, merge, publish, distribute, sublicense, and/or sell copies of the
Software, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
