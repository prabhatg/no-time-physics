; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (+ (* a a) (* b b)) (* d d)) 1.0))
(assert
 (let ((?x201 (* d d)))
(let ((?x139 (* b b)))
(let ((?x180 (+ ?x139 ?x201)))
(> ?x180 1.0)))))
(check-sat)
