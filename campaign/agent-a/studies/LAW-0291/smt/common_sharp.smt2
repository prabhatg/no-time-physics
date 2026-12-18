; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (= (* 7.0 x) 1.0))
(assert
 (let ((?x139 (- 1.0 x)))
 (= (/ (* 3.0 a) 4.0) ?x139)))
(assert
 (let ((?x102 (+ 1.0 x)))
 (= a ?x102)))
(assert
 (let ((?x102 (+ 1.0 x)))
 (let ((?x69 (* 9.0 a)))
 (let ((?x78 (/ ?x69 10.0)))
 (<= ?x78 ?x102)))))
(assert
 (let ((?x139 (- 1.0 x)))
(let ((?x69 (* 9.0 a)))
(let ((?x78 (/ ?x69 10.0)))
(>= ?x78 ?x139)))))
(check-sat)
