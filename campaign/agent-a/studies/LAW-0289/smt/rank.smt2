; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun e () Real)
(declare-fun f () Real)
(assert
 (= (+ (+ a b) c) 0.0))
(assert
 (let ((?x9 (* d d)))
 (= (* a b) ?x9)))
(assert
 (let ((?x52 (* e e)))
 (let ((?x46 (* b c)))
 (= ?x46 ?x52))))
(assert
 (let ((?x55 (* f f)))
 (= (* c a) ?x55)))
(assert
 (or (and (distinct a 0.0) true) (and (distinct b 0.0) true) (and (distinct c 0.0) true) (and (distinct d 0.0) true) (and (distinct e 0.0) true) (and (distinct f 0.0) true)))
(check-sat)
