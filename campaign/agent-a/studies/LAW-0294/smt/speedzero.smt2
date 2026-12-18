; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (< (/ 23357.0 100000.0) t))
(assert
 (> (/ 11679.0 50000.0) t))
(assert
 (let ((?x96 (* 20.0 t)))
(let ((?x75 (^ t 3.0)))
(let ((?x35 (* 8.0 ?x75)))
(let ((?x41 (^ t 4.0)))
(let ((?x48 (* 74.0 ?x41)))
(let ((?x80 (^ t 5.0)))
(let ((?x85 (* 8.0 ?x80)))
(let ((?x39 (- (- (- (* 5.0 (^ t 8.0)) (* 20.0 (^ t 7.0))) ?x85) ?x48)))
(let ((?x67 (+ (- (- ?x39 ?x35) ?x96) 5.0)))
(= ?x67 0.0)))))))))))
(check-sat)
