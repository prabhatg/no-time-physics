; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a b))
(assert
 (= b c))
(assert
 (= c d))
(assert
 (let ((?x42 (* d d)))
(let ((?x37 (* a a)))
(and (distinct ?x37 ?x42) true))))
(check-sat)
