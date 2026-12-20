; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun s () Real)
(assert
 (= (/ 1.0 3.0) a))
(assert
 (= b 1.0))
(assert
 (= d 3.0))
(assert
 (= s 2.0))
(assert
 (let ((?x125 (* s s)))
(<= ?x125 (* (* (* d d) a) b))))
(check-sat)
