; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun p () Real)
(assert
 (let ((?x105 (+ c d)))
 (let ((?x77 (+ a b)))
 (= ?x77 ?x105))))
(assert
 (and (distinct (* p (+ a b)) (* p (+ c d))) true))
(check-sat)
