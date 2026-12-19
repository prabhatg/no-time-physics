; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= k 2.0))
(assert
 (= a 1.0))
(assert
 (= b 3.0))
(assert
 (= c (* (* k k) a)))
(assert
 (= d (* (* k k) b)))
(assert
 (and (distinct c a) true))
(assert
 (let ((?x121 (* c b)))
 (and (distinct ?x121 0.0) true)))
(assert
 (let ((?x98 (* a d)))
(let ((?x121 (* c b)))
(= ?x121 ?x98))))
(check-sat)
