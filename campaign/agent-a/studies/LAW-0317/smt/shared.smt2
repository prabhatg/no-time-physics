; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun w () Real)
(assert
 (= a 1.0))
(assert
 (= b 0.0))
(assert
 (= c 0.0))
(assert
 (= d (- 1.0)))
(assert
 (= x 0.0))
(assert
 (= y 1.0))
(assert
 (= z 1.0))
(assert
 (= w 0.0))
(assert
 (let ((?x2234 (* b w)))
(let ((?x1101 (* a y)))
(let ((?x1032 (+ ?x1101 ?x2234)))
(and (distinct ?x1032 (+ (* x b) (* y d))) true)))))
(check-sat)
