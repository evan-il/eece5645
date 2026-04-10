import numpy as np
from time import time
import sys,argparse
from pyspark import SparkContext

if __name__=="__main__":
    parser = argparse.ArgumentParser(description = '',formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument('data', help = '')
    parser.add_argument('--gain',default=0.001,type=float, help="Gain")
    parser.add_argument('--outputfile', help='Output file')
    parser.add_argument('--output', default=None, help='')

    verbosity_group = parser.add_mutually_exclusive_group(required=False)
    verbosity_group.add_argument('--verbose', dest='verbose', action='store_true')
    verbosity_group.add_argument('--silent', dest='verbose', action='store_false')
    parser.set_defaults(verbose=False)
 
    args = parser.parse_args()

    sc = SparkContext(appName='Project')

    if not args.verbose :
        sc.setLogLevel("ERROR")

    if args.output is None:
       print('1')
    else:
       print('2')
