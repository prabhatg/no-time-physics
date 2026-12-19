; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (> r 0.0))
(assert
 (= (+ (- r) s) 0.0))
(assert
 (let ((?x216 (* 2.0 r)))
(let ((?x127 (+ r s)))
(and (distinct ?x127 ?x216) true))))
(check-sat)
