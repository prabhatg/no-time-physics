; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> c 0.0))
(assert
 (> d 0.0))
(assert
 (>= c 1.0))
(assert
 (let ((?x10296 (* 2.0 b)))
 (>= d ?x10296)))
(assert
 (let ((?x8712 (+ c d)))
(< ?x8712 (+ (* 2.0 b) 1.0))))
(check-sat)
