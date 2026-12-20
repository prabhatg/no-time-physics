; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun s () Real)
(declare-fun d () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> c 0.0))
(assert
 (> s 0.0))
(assert
 (>= d 0.0))
(assert
 (let ((?x111 (+ (* s (+ (+ a b) c)) (* d (+ (+ (* a b) (* a c)) (* b c))))))
(<= ?x111 0.0)))
(check-sat)
