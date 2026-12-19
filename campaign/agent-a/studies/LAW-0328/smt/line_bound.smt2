; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (>= a 1.0))
(assert
 (let ((?x27 (- a 1.0)))
 (>= d ?x27)))
(assert
 (> c 0.0))
(assert
 (let ((?x31 (* c d)))
(< ?x31 (* c (- a 1.0)))))
(check-sat)
