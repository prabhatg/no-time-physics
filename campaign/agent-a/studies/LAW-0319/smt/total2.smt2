; benchmark generated from python API
(set-info :status unknown)
(declare-fun L0 () Int)
(declare-fun L1 () Int)
(declare-fun J1 () Int)
(declare-fun J0 () Int)
(assert
 (let ((?x39 (- (+ (- L1 L0) J0) J1)))
(let ((?x37 (- (+ (- L0 L1) J1) J0)))
(and (distinct (+ ?x37 ?x39) (+ (- L0 L1) (- L1 L0))) true))))
(check-sat)
