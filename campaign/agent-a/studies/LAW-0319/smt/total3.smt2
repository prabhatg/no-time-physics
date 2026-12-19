; benchmark generated from python API
(set-info :status unknown)
(declare-fun L1 () Int)
(declare-fun L2 () Int)
(declare-fun L0 () Int)
(declare-fun J2 () Int)
(declare-fun J1 () Int)
(declare-fun J0 () Int)
(assert
 (let ((?x47 (- (+ (- L2 L1) J1) J2)))
(let ((?x39 (- (+ (- L1 L0) J0) J1)))
(let ((?x71 (- (+ (- L0 L2) J2) J0)))
(and (distinct (+ ?x71 ?x39 ?x47) (+ (- L0 L2) (- L1 L0) (- L2 L1))) true)))))
(check-sat)
