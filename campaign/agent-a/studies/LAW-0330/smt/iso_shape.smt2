; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x28 (* z z)))
 (let ((?x29 (+ (+ (* x x) (* y y)) ?x28)))
 (= ?x29 (+ 1.0 (* (* (* 2.0 x) y) z))))))
(assert
 (let ((?x45 (- (+ (- 8.0) (* 16.0 (+ (+ (* x x) (* y y)) (* z z)))) (* (* (* 64.0 x) y) z))))
(and (distinct ?x45 (- 8.0 (* (* (* 32.0 x) y) z))) true)))
(check-sat)
