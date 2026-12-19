; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(assert
 (> a 0.0))
(assert
 (= (* 4.0 s) a))
(assert
 (> t 0.0))
(assert
 (let ((?x23 (* t t)))
 (= ?x23 (+ 1.0 (* s s)))))
(assert
 (= (* (* (* 8.0 s) t) u) a))
(assert
 (<= (/ 1.0 2.0) u))
(check-sat)
