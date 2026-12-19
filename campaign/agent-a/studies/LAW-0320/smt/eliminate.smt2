; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(assert
 (let ((?x96 (* d x)))
 (= ?x96 c)))
(assert
 (= y (- a (* b x))))
(assert
 (let ((?x71 (* d y)))
(and (distinct ?x71 (- (* a d) (* b c))) true)))
(check-sat)
