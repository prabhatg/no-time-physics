; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun t () Real)
(declare-fun b () Real)
(assert
 (= (/ 32.0 81.0) v))
(assert
 (= t v))
(assert
 (let ((?x80 (* 5.0 v)))
 (= b ?x80)))
(assert
 (> (/ (- (* v b) (* t t)) 16.0) 0.0))
(check-sat)
