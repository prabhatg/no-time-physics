; benchmark generated from python API
(set-info :status unknown)
(declare-fun spin () Int)
(declare-fun source () Int)
(assert
 (= spin 2))
(assert
 (and (distinct source spin) true))
(assert
 (let ((?x1788 (+ source spin)))
(let (($x2221 (>= ?x1788 0)))
(let (($x1851 (>= spin 0)))
(let (($x2625 (>= source 0)))
(and $x2625 $x1851 true $x2221 (>= (+ source 0) spin) (>= (+ spin 0) source) (= (mod (+ ?x1788 0) 2) 0)))))))
(check-sat)
