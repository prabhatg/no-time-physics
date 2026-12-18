; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun c () Real)
(assert
 (let ((?x42 (* 2.0 u)))
 (= ?x42 (+ v w))))
(assert
 (let ((?x46 (* 2.0 c)))
 (= ?x46 (- v w))))
(assert
 (let ((?x208 (+ u c)))
(and (distinct ?x208 v) true)))
(check-sat)
