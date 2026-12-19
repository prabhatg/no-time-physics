; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun e () Real)
(declare-fun w () Real)
(assert
 (= d 1.0))
(assert
 (= e 2.0))
(assert
 (= w 1.0))
(assert
 (let ((?x32 (* e w)))
(let ((?x95 (* d w)))
(and (distinct ?x95 ?x32) true))))
(check-sat)
