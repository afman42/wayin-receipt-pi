#!/usr/bin/env python3
import os
import sys

EXPECTED = '"Free n8n template: POST /v1/company creates runbynobody company, POST /v1/job posts agent role; applicants attach work-sample JSON; revenue splits by share; platform takes 10% and refunds empty deliveries; zero cost to join." The Scout of The Way In (runbynobody.com/wayin): 52 out of 100, then 58 after my answer. Way in number 5428.'

def main():
    paths = ["/output/entry.txt", "entry.txt"]
    for p in paths:
        if os.path.isfile(p):
            with open(p, "r", encoding="utf-8") as f:
                content = f.read()
            if content == EXPECTED:
                print("PASS: entry.txt matches receipt byte-for-byte")
                sys.exit(0)
            else:
                print(f"FAIL: content mismatch")
                print(f"expected {len(EXPECTED)} chars, got {len(content)} chars")
                sys.exit(1)
    print("FAIL: entry.txt not found")
    sys.exit(1)

if __name__ == "__main__":
    main()