; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= c 3.0))
(assert
 (= d 4.0))
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (= z 0.0))
(assert
 (= u 1.0))
(assert
 (and (distinct (* (* (* (- a c) (- b d)) (- a d)) (- b c)) 0.0) true))
(assert
 (let ((?x241 (- b c)))
(and (distinct (* (* (* (- a c) (- b d)) (- (- a d) u)) ?x241) (* (* (* (- a c) (- (- b d) u)) (- a d)) ?x241)) true)))
(check-sat)
