; benchmark generated from python API
(set-info :status unknown)
(declare-fun J0 () Int)
(declare-fun J1 () Int)
(declare-fun J2 () Int)
(declare-fun J3 () Int)
(declare-fun J4 () Int)
(declare-fun J5 () Int)
(declare-fun J6 () Int)
(declare-fun J7 () Int)
(declare-fun L0 () Int)
(declare-fun L1 () Int)
(declare-fun L2 () Int)
(declare-fun L3 () Int)
(declare-fun L4 () Int)
(declare-fun L5 () Int)
(declare-fun L6 () Int)
(declare-fun L7 () Int)
(assert
 (>= J0 0))
(assert
 (>= J1 0))
(assert
 (>= J2 0))
(assert
 (>= J3 0))
(assert
 (>= J4 0))
(assert
 (>= J5 0))
(assert
 (>= J6 0))
(assert
 (>= J7 0))
(assert
 (= J0 1))
(assert
 (= J1 0))
(assert
 (= L0 0))
(assert
 (= L1 0))
(assert
 (= L2 0))
(assert
 (= L3 0))
(assert
 (= L4 0))
(assert
 (= L5 0))
(assert
 (= L6 0))
(assert
 (= L7 0))
(assert
 (let ((?x39 (- (+ (- L1 L0) J0) J1)))
(= ?x39 1)))
(check-sat)
