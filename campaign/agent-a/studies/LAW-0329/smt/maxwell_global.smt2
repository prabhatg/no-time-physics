; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= a b))
(assert
 (= c d))
(assert
 (= a 0.0))
(assert
 (= c 1.0))
(assert
 (let ((?x46 (* c c)))
(let ((?x37 (* a a)))
(and (distinct ?x37 ?x46) true))))
(check-sat)
