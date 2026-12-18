; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun l () Real)
(assert
 (> g 0.0))
(assert
 (< g 1.0))
(assert
 (let ((?x100 (* 2.0 l)))
 (= ?x100 (- g))))
(assert
 (= (^ (+ g (* 2.0 l)) 2.0) 0.0))
(check-sat)
