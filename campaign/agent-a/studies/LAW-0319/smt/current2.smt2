; benchmark generated from python API
(set-info :status unknown)
(declare-fun J0 () Int)
(declare-fun J1 () Int)
(declare-fun L0 () Int)
(declare-fun L1 () Int)
(assert
 (>= J0 0))
(assert
 (>= J1 0))
(assert
 (= J0 1))
(assert
 (= J1 0))
(assert
 (= L0 0))
(assert
 (= L1 0))
(assert
 (let ((?x39 (- (+ (- L1 L0) J0) J1)))
(= ?x39 1)))
(check-sat)
