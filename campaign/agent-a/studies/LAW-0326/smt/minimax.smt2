; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun e () Real)
(assert
 (>= a 0.0))
(assert
 (>= c 0.0))
(assert
 (let ((?x29 (* b b)))
 (let ((?x28 (* a c)))
 (>= ?x28 ?x29))))
(assert
 (<= a (+ 1.0 e)))
(assert
 (>= b (- 1.0 e)))
(assert
 (<= c e))
(assert
 (let ((?x39 (* 3.0 e)))
(< ?x39 1.0)))
(check-sat)
