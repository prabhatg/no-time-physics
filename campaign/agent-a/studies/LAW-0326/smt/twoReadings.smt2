; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun u () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(declare-fun r () Real)
(assert
 (> g 0.0))
(assert
 (= (* g (+ r t)) (* g (+ s u))))
(assert
 (let ((?x53 (* g s)))
 (let ((?x102 (* g r)))
 (= ?x102 ?x53))))
(assert
 (or (and (distinct r s) true) (and (distinct t u) true)))
(check-sat)
