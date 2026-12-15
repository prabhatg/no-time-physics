import sys,csv
sys.path.insert(0,'..')
from grid import grid
for r in csv.DictReader(open('parameters.csv')):
 print(r['X'],r['invH'],r['dG'],r['dE'],*grid(8,8,1,0,2).split()[5:])
