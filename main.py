"""CLI for Dataset Catalog Agent. Mock/offline by default."""
import argparse
from dataset_catalog_agent import run_demo

def main():
    ap=argparse.ArgumentParser(description="Dataset Catalog Agent")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
