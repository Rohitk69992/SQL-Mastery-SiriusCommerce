import argparse
from generator.load import *

def fresh_small(name=SMALL,seed=SEED):
    c=master()
    discard(c,name)
    c.close()
    migrate(name)
    return populate(name,'small',seed)

if __name__=='__main__':
    fresh_small()
