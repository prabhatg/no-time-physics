; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun n () Real)
(declare-fun g () Real)
(declare-fun r () Real)
(assert
 (= a 1.0))
(assert
 (= n 1.0))
(assert
 (= g 1.0))
(assert
 (= r 2.0))
(assert
 (= (* (* (* n r) (^ (/ g r) 2.0)) (* a r)) (* (* (* n g) g) a)))
(assert
 (let ((?x242 (/ n a)))
 (let ((?x236 (* a r)))
 (let ((?x68 (* n r)))
 (let ((?x197 (/ ?x68 ?x236)))
 (= ?x197 ?x242))))))
(assert
 (let ((?x236 (* a r)))
(and (distinct ?x236 a) true)))
(check-sat)
