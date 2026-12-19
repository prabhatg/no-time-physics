; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> d 0.0))
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (>= c 0.0))
(assert
 (let ((?x116 (* d d)))
(let ((?x100 (* ?x116 d)))
(< (* (* (+ a d) (+ b d)) (+ c d)) ?x100))))
(check-sat)
