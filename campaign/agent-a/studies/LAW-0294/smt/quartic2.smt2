; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (> t 0.0))
(assert
 (> (/ 1.0 2.0) t))
(assert
 (let ((?x26 (* 6.0 t)))
(let ((?x77 (^ t 2.0)))
(let ((?x62 (* 42.0 ?x77)))
(let ((?x75 (^ t 3.0)))
(let ((?x86 (* 18.0 ?x75)))
(let ((?x41 (^ t 4.0)))
(let ((?x52 (* 102.0 ?x41)))
(let ((?x80 (^ t 5.0)))
(let ((?x98 (* 18.0 ?x80)))
(let ((?x24 (^ t 6.0)))
(let ((?x28 (* 42.0 ?x24)))
(let ((?x78 (+ (+ (- (* 13.0 (^ t 8.0)) (* 6.0 (^ t 7.0))) ?x28) ?x98)))
(<= (+ (- (+ (+ (- ?x78 ?x52) ?x86) ?x62) ?x26) 13.0) 0.0))))))))))))))
(check-sat)
