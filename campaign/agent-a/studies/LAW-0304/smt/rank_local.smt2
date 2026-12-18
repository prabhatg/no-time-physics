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
 (= d 0.0))
(assert
 (let ((?x63 (* b c)))
(let ((?x48 (* a d)))
(= ?x48 ?x63))))
(check-sat)
