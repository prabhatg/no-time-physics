; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun p () Real)
(declare-fun e () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(assert
 (= (- d c) (- (+ (* (- 2.0) e) p) q)))
(assert
 (let ((?x112 (* 2.0 e)))
(and (distinct (- (+ (- a d) p) (+ (- a c) q)) ?x112) true)))
(check-sat)
