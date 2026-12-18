; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x69 (* a b)))
 (let ((?x65 (* c c)))
 (< ?x65 ?x69))))
(assert
 (<= (- (+ a b) (* 2.0 c)) 0.0))
(check-sat)
