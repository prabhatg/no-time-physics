"""Prove that every length and target column hits a verified local template."""
import csv
cases=set()
for r in csv.DictReader(open('windows.csv')):
    assert int(r['unresolved'])==int(r['extra_groups'])==0
    cases.add(tuple(int(r[k]) for k in ['A','R','M','B']))
with open('coverage.smt2','w') as f:
    print('''(set-logic QF_LIA)
(set-option :timeout 30000)
(declare-const L Int)
(declare-const j Int)
(assert (and (>= L 2) (>= j 0) (<= j L)))
(define-fun trim ((a Int)) Int (ite (< a (- 5)) (- 99) (ite (> a 7) 99 a)))
(define-fun A () Int (trim (- j)))
(define-fun R () Int (trim (- 1 j)))
(define-fun M () Int (trim (- (div L 2) j)))
(define-fun B () Int (trim (- L j)))''',file=f)
    for case in sorted(cases):
        row=' '.join(f'(= {a} {b if b>=0 else "(- "+str(-b)+")"})' for a,b in zip('ARMB',case))
        print(f'(assert (not (and {row})))',file=f)
    print('(check-sat)',file=f)
print('excluded verified signatures',len(cases))
