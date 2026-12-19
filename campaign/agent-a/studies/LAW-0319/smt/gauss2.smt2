; benchmark generated from python API
(set-info :status unknown)
(declare-fun J0 () Int)
(declare-fun L0 () Int)
(declare-fun J1 () Int)
(declare-fun L1 () Int)
(assert
 (let ((?x39 (- (+ (- L1 L0) J0) J1)))
(let ((?x37 (- (+ (- L0 L1) J1) J0)))
(or (and (distinct ?x37 (- (- L0 J0) (- L1 J1))) true) (and (distinct ?x39 (- (- L1 J1) (- L0 J0))) true)))))
(check-sat)
