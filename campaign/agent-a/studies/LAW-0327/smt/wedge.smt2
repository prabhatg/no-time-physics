; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun y () Real)
(declare-fun s () Real)
(declare-fun x () Real)
(assert
 (= (- (* a d) (* b c)) 1.0))
(assert
 (let ((?x161 (- (* (+ (* a x) (* b y)) (+ (* c r) (* d s))) (* (+ (* a r) (* b s)) (+ (* c x) (* d y))))))
(and (distinct ?x161 (- (* x s) (* y r))) true)))
(check-sat)
