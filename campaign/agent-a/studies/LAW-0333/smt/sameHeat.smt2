; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> c 0.0))
(assert
 (> d 0.0))
(assert
 (= (+ a b) (+ c d)))
(assert
 (let ((?x107 (* c d)))
(let ((?x55 (* a b)))
(and (distinct ?x55 ?x107) true))))
(check-sat)
