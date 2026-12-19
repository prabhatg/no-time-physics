; benchmark generated from python API
(set-info :status unknown)
(declare-fun spin () Int)
(declare-fun source () Int)
(assert
 (= spin 1))
(assert
 (and (distinct source spin) true))
(assert
 (let ((?x1399 (+ source spin)))
(let (($x1422 (>= ?x1399 0)))
(let (($x809 (>= spin 0)))
(let (($x840 (>= source 0)))
(and $x840 $x809 true $x1422 (>= (+ source 0) spin) (>= (+ spin 0) source) (= (mod (+ ?x1399 0) 2) 0)))))))
(check-sat)
