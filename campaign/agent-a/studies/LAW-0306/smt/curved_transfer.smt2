; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x100 (* (/ 12.0 25.0) u)))
 (let ((?x602 (+ z ?x100)))
 (= (+ x (* (/ 12.0 25.0) y)) ?x602))))
(assert
 (= (+ x (* (/ 147.0 100.0) y)) (+ z (* (/ 147.0 100.0) u))))
(assert
 (and (distinct y u) true))
(check-sat)
