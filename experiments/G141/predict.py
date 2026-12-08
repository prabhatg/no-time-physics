from common import load_cases, write_rows
from ranging import experiment
import sys
if __name__ == '__main__':
    rows=[]
    for case in load_cases():
        value, rival, auxiliary=experiment('G141',case,True)
        readings=dict(predicted=value,rival=rival)
        rows.append(dict(**case,**readings))
    write_rows(sys.argv[1],rows)
