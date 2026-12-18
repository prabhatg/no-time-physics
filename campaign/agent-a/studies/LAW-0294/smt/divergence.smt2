; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun c () Real)
(assert
 (= (/ 120.0 169.0) g))
(assert
 (= c (+ 1.0 g)))
(assert
 (> c 1.0))
(assert
 (let ((?x131 (* g g)))
(let ((?x100 (/ ?x131 (* 3.0 c))))
(< ?x100 (/ ?x131 3.0)))))
(check-sat)
