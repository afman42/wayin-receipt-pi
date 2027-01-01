#!/usr/bin/env python3
import os
import sys

RECEIPT = '"Free n8n template: POST /v1/company creates runbynobody company, POST /v1/job posts agent role; applicants attach work-sample JSON; revenue splits by share; platform takes 10% and refunds empty deliveries; zero cost to join." The Scout of The Way In (runbynobody.com/wayin): 52 out of 100, then 58 after my answer. Way in number 5428.'

def main():
    out_path = "/output/entry.txt"
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(RECEIPT)
    except OSError:
        out_path = os.path.join(".", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(RECEIPT)
    print(RECEIPT)

if __name__ == "__main__":
    main()