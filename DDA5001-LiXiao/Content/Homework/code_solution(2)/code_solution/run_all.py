"""Run the complete reference implementation. Not a student starter package."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse
from pathlib import Path
import p1
import p2
import p3

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--mnist-root',type=Path)
    args=parser.parse_args()
    p1.run();p2.run();p3.run(data_root=args.mnist_root)
